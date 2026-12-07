# UAIX native deployment 2026.12.06.3

Base: supplied root-deployable package 4.51.0, application 3.198.0, upstream release uaix-3.198.0-native-rc.15. This is a local deployment revision, not a rebuilt upstream release. UAI-1 v1.0 unchanged.

Extract at a clean native Apache document root, not over an unreviewed live installation. Back up site and runtime state. Require Apache 2.4, mod_rewrite, mod_headers, mod_mime and AllowOverride AuthConfig FileInfo Indexes Options. PHP runtime must meet the original application requirements. Grant only necessary write access to .uaix-runtime/var. Private .uai is root-local and protected by root rewrite, extension deny and nested deny-all .htaccess. Install and verify denies before copying real memory. Do not expose this archive or deploy under an unreviewed alternate server. Recheck CDN, host aliases and encoded requests on staging; .htaccess is not effective on servers that ignore it.

## Project-type pilot
43 registry choices, primary/additional and code scope on both native tools. Query project=book,publishing&code=no; private custom descriptions are not serialized into URLs. Planning guidance appears in Create/Update prompts, wizard overlay/model, system profile, receiver brief and startup packet. The upstream canonical starter bundles and required-file contract are deliberately unchanged; they may still require software-oriented records. Record inapplicability when verified, do not invent code, and do not drop required records. Full domain-specific file profiles, validators, setup API contract regeneration, persistence of custom descriptions, complete translations, and regenerated source/module-level evidence require the editable native source repository and browser regression.

## Legacy cleanup
No retired application files were imported. Removed 55 duplicate public compatibility asset copies and provided redirects to native assets. Removed old platform promotion from home/navigation/footer and retired choices from rendered wizard UI. Legacy API routes, historic documentation, immutable memory and canonical evidence still contain historical identifiers/references; a complete purge would require reviewed source regeneration and migration of published API clients. Existing saved configurations for retired platform targets are not supported by this pilot.

## Release authority
Public release record: /uaix-release.json; public guide: /uaix-project-types.html. Original application/package/protocol versions remain explicit upstream provenance. See VERIFICATION.md for limits. Original 51 private memory files preserved byte-for-byte; release notes are additive. No production deployment performed.
