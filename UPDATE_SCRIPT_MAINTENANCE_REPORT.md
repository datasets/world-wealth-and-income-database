## Update Script Maintenance Report

Date: 2026-03-04

- Root cause: repository had no executable updater/workflow despite explicit CSV resource URLs in `datapackage.json`.
- Fixes made: added `scripts/update.py` to sync `data/data.csv` and `data/notes.csv` from resource URLs with schema-shape guards.
- Automation: added first scheduled/manual workflow with explicit `permissions: contents: write` and commit-if-changed behavior.
- Validation: ran updater locally; both historical CKAN storage URLs now return HTTP 403, so no data files were overwritten.
- Known blocker: upstream resource URLs in `datapackage.json` are currently access-restricted (`403 Forbidden`).
