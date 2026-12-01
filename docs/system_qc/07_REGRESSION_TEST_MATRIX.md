# 07 — Regression Test Matrix

**Date:** 2026-11-27. Python test execution `NOT_TESTED`: `python`/`py` resolve to WindowsApps aliases and process launch failed (`ResourceUnavailable` / file inaccessible). No alternate interpreter found in queried standard locations. Node v24.18.0/npm 11.16.0 respond. No tests were marked PASS by inference.

| Test | Route/fixture | Expected evidence | Result |
|---|---|---|---|
| Generate one poster | `/api/generate`, stable asset fixture | Doc/layers/QA/PSD/preview | NOT_TESTED; source call chain found. |
| Generate variants | `/api/generate_variants` | Variant docs, distinct previews and QA | NOT_TESTED. |
| Redesign text + objects | `/api/redesign`, `06_canva_design.jpg` or `07_overlapping.jpg` | OCR confidence, masks/layers/composite | NOT_TESTED; project records real-sample defects. |
| Product retouch | `/api/retouch`, product fixture | before/after, layer stack, masks | NOT_TESTED. |
| Banner decomposition | `/api/banner_decompose` | progression/layer sheet, PSD, warnings | NOT_TESTED. |
| Poster decomposition | direct engine if callable | doc and PSD | NOT_TESTED; route MISSING. |
| Reconstruct region | editor `/reconstruct` | before/after and history | NOT_TESTED. |
| Edit text | Editor controls | text_data/native visibility in Photoshop | NOT_TESTED. |
| Edit mask/group | `/segment`, `/group` | alignment and group state | NOT_TESTED. |
| Autosave/version/restore | project routes | recovery and snapshots | NOT_TESTED. |
| PSD export/readback | `/export_psd`, Node ag-psd | QA3 dimensions/layers/composite | NOT_TESTED now; historical artifacts are not rerun evidence. |
| Photoshop GUI | Open PSD in target Photoshop | visual comparison and human status | NOT_TESTED; human review required. |
| JSON KB retrieval | `query_for_brief` | expected known industry/brand rules | Call chain FOUND; runtime NOT_TESTED. |
| Markdown retrieval | standards query | retrieved chunks with citations | MISSING. |
| Offline inference | isolated network, OCR/RMBG/SAM/LaMa | no outbound calls, readiness/fallback | NOT_TESTED. |
| UI E2E | browser automation | controls/network/editor assertions | NOT_TESTED; no Playwright suite found. |
| Failure behavior | missing/corrupt image/model/PSD | clear error, no false PASS | NOT_TESTED. |

## Safe execution note

Do not clear `tests/output` or project artifacts to run existing regressions: `run_regression_tests.py` deletes/recreates its output directory. Use disposable workspace or backup/isolated fixture before execution. This audit did not invoke it.
