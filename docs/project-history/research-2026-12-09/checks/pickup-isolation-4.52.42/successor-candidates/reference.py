"""Private candidate evaluation only. No network, active registry, authentication or mutation adapter.
Inputs named observed/authorized are from a trusted test harness or future enforcing server,
never from request/profile content. A positive result is eligibility, not execution.
"""
import hashlib, json
from pathlib import Path
from urllib.parse import urlsplit
from jsonschema import Draft202012Validator, FormatChecker


def sha(data):
    return hashlib.sha256(data).hexdigest()


def strict_load(raw):
    def pairs(items):
        out = {}
        for k, v in items:
            if k in out:
                raise ValueError('duplicate JSON key')
            out[k] = v
        return out
    return json.loads(raw, object_pairs_hook=pairs, parse_constant=lambda s: (_ for _ in ()).throw(ValueError(s)))


def valid(schema, value):
    return Draft202012Validator(schema, format_checker=FormatChecker()).is_valid(value)


def load_candidate(path, expected_sha, expected_format):
    raw = Path(path).read_bytes()
    if not expected_sha or sha(raw) != expected_sha:
        raise ValueError('candidate pin mismatch')
    doc = strict_load(raw)
    if (doc.get('format'), doc.get('version'), doc.get('status')) != (expected_format, '1.0.0', 'candidate-not-adopted'):
        raise ValueError('candidate identity mismatch')
    for key, schema in doc.items():
        if key.endswith('Schema'):
            Draft202012Validator.check_schema(schema)
    return doc


def historical_label(cap, root, legacy):
    if not valid(cap['legacyReferenceSchema'], legacy):
        return None
    row = cap['legacySources'].get(legacy['source'])
    if not row or row['sha256'] != legacy['sha256']:
        return None
    # Resolve only an allowlisted path from the pinned registry.
    try:
        if sha((Path(root) / legacy['source']).read_bytes()) != row['sha256']:
            return None
    except OSError:
        return None
    return row['levels'].get(legacy['level'])


def resolve_binding(contract, request, observed_method):
    if not valid(contract['requestSchema'], request):
        return None
    op = contract['operation']
    if request['operationId'] != op['id'] or not valid(contract['operationSchema'], op):
        return None
    ids = [b['id'] for b in op['bindings']]
    if len(set(ids)) != len(ids):
        return None
    b = next((b for b in op['bindings'] if b['id'] == request['bindingId']), None)
    if not b or b['method'] != observed_method:
        return None
    return b


def assess(contract, request, observed_method, observed_abilities, scope,
           principal=None, authorized=False, consent=False):
    binding = resolve_binding(contract, request, observed_method)
    if not binding or request['resourceScope'] != scope:
        return 'blocked'
    if any(observed_abilities.get(a) != 'supported' for a in binding['requiredAbilities']):
        return 'blocked'
    if binding['authority'] == 'authenticated-owned' and (not principal or authorized is not True):
        return 'blocked'
    if binding['effect'] == 'mutation':
        if consent is not True:
            return 'human-review-required'
        if not valid(contract['operation']['inputSchema'], request.get('input')):
            return 'input-required'
    elif 'input' in request:
        return 'input-required'
    return 'eligible'


def verify_readback(contract, completed, identity, observed_method, observed_bytes,
                    read_authorized, observed_url):
    if read_authorized is not True or observed_method != 'GET' or not isinstance(observed_bytes, bytes):
        return False
    if not valid(contract['resultSchema'], completed) or completed['state'] != 'completed':
        return False
    if observed_url != completed['readbackUrl']:
        return False
    u = urlsplit(observed_url)
    # This reference only verifies reserved synthetic origin; production URI policy is a separate gate.
    if u.scheme != 'https' or u.netloc != 'example.invalid' or u.query or u.fragment:
        return False
    for k in ('contractId', 'contractVersion', 'operationId', 'requestId', 'resourceScope', 'resultId'):
        if identity.get(k) != completed[k]:
            return False
    return sha(observed_bytes) == completed['resultSha256']
