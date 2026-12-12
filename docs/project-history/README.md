# UAIX project history and migration

The owner has directed migration of historical wiki records into repository-local `docs/` because UAIX now lives in GitHub. This directory is the staging and retrieval index for history already verified; it is not proof the old wiki has been copied.

- [GitHub commit chronology](github-commits.json): eight commits actually returned by the connected GitHub read, with exact hashes, dates, messages and links.
- [Migration status and unresolved source inventory](migration-status.json): seven existing typed retrieval pointers, expected digests, access results and the verified remote release identity.
- [Existing local release evidence](../../.uai/deployment/): historical records are preserved in place; this link is not an assertion that they are all fit for public publication.
- [Existing effective setup](../../.uai/system-profile.uai#effective-setup-configuration): controls active routing; old wiki pointers stay available until verified migration.

Public GitHub source: https://github.com/MichaelKappel/UAIX.org/tree/271ddd9a81a3c266fe6590c12032dc457578c6ce. The observed remote release identifies package 4.51.0, application 3.198.0, deployment 2026.12.06.52. The current 4.51.2 private candidate extends the local 4.51.1 handoff; neither is asserted to be an official remote release.

## Completion gate

Retrieve the actual authorized legacy AIWikis files and any GitHub Wiki pages (including referenced attachments and linked reports), inventory revisions and source hashes, copy retained historical evidence to a suitable docs subtree without overwriting current knowledge, verify exact bytes or explicitly documented transformations, reconcile typed pointers and relative links, check destination visibility and rights, then switch the effective backend. Never treat Git commit messages or a pointer inventory as substitutes for the historical source. Keep originals and rollback routing until cutover is verified. No external writes or publication performed.

## Independent research initiative

[New research campaign and integration plan](research-2026-12-09/README.md) is separate from historical wiki migration. Ten assignments are prepared; returned evidence is not yet observed. Current package identity is in the [snapshot manifest](../../.uai/exports/private-handoff-manifest.json); the earlier candidate comparison above is historical.
