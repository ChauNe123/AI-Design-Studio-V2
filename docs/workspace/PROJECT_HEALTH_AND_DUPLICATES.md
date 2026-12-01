# Workspace Health & Duplicate Audit

**Audit date:** 2026-11-26. **Scope:** static inspection of current V2 files, hashes, selected source routes, project QA metadata, and selected visual sheets. No source-code edits, regression tests, Photoshop GUI approval, file moves/deletions, commit, or push were performed.

## Executive assessment

The workspace is understandable once the new `docs/workspace/` map is used. Source folders should stay in place: Python imports, server routes, project JSON and historical artifacts depend on current paths. No destructive cleanup is justified by file-hash equality alone.

The project is **not production-ready as an end-to-end precision layer extractor** based on the checked samples. Automated PSD structure checks can pass while visual extraction remains poor. The most actionable findings are the unregistered poster path, misleading QA badge semantics, inconsistent version strings, and uneven project QA metadata described below.

## Inventory snapshot

The inventory CSV covers **610 files / 673,412,154 bytes** at scan time, excluding `.git/`, `node_modules/`, `__pycache__/`, and the inventory CSV itself (self-hashing would be unstable). It records relative path, top-level category, extension, byte size, whether Git currently tracks the path, and SHA-256. It includes source, docs, models, project artifacts, and ignored test outputs.

Full workspace including excluded dependencies/cache is materially larger (prior filesystem scan: 8,912 files, 933 directories, about 1.54 GB). Those are scan-time figures, not live counters. `node_modules/` accounted for about 562 MB, `.git/` about 303 MB, model weights about 358 MB, and `projects/` about 169 MB. The byte totals overlap by directory categories only when comparing totals at different scopes; use the CSV for the exact hashed-file scope.

**Markdown count:** a recursive current scan found **64 Markdown files total** (12 root + 52 under `docs/`; no other Markdown locations in the scanned workspace). This finalized inventory includes the two workspace Markdown files but excludes the CSV itself to avoid a self-referential hash. It therefore lists 63 Markdown rows. The previous 62 count predates the two workspace docs.

## Exact duplicate groups by SHA-256

19 groups / 42 paths were found in the current hash scan. Equal hashes prove byte-identical contents, not whether a file is safe to remove.

### Likely intentional copies or test outputs

- `exports/background_cleaned.jpg` = `tests/output/v16_audit_garena/background_cleaned.jpg`.
- Melbourne background: `exports/melbourne_background_cleaned.jpg` = `projects/melbourne_xpress_cabs/background_cleaned.jpg`.
- Melbourne sheet: `exports/melbourne_visual_audit_sheet.jpg` = `projects/melbourne_xpress_cabs/Melbourne_Xpress_Cabs_Layers_Sheet.jpg` = `projects/melbourne_xpress_cabs/visual_audit_sheet.jpg`.
- RabbitTank PSD and its test output PSD are identical; same for before/after JPG and masks sheet.
- Garena visual audit export matches two generated test sheets.
- Test fixture images are copied into corresponding `tests/output/*/source_reference.png` directories by design.
- Garena test output `design_document.json` = `versions/v001.json`; generated snapshot representation.
- Retouch top-lid masks are identical across Curves and Color Balance adjustments; reuse can be intentional.
- `projects/hera_car_rental_v2_baseline/input_upscaled_1920x1920.png` = `source_reference.png`.
- Happy Week v001/v002 share the original input and upscaled source/reference images; preserving these supports reproducibility across versions.
- Retouch `source_reference.png` = `layers/00_Background.png`; likely intentional base-layer copy.
- `_hero_refined.png` = `mask_04_Curves1_ProductSilhouette.png`; confirm whether both names should remain if test output storage is later pruned.

These duplicates do not inherently change runtime behavior. They do consume disk space or make it less obvious which output is canonical. `tests/output/` is Git-ignored; tracked `exports/` and `projects/` copies remain part of the public repository snapshot.

### Items requiring code/test review before calling them defects

- `assets/logos/✅ SAFE DRIVE.png` = `tests/fixtures/05_transparent_png.png`. The fixture name says transparent, but the fixture inspected during audit is RGB. `tests/run_regression_tests.py` can instead copy a machine-specific `D:\CanvaSafeDrive\...` file if present, so test behavior may differ across PCs. Verify alpha-channel assertions and fixture setup before changing the fixture.
- Garena masks `m_Buc_Vinh_Quang_So_2_Left_f032.png` and `m_Buc_Vinh_Quang_So_3_Right_2d45.png` are byte-identical rectangular masks. This may be a shared crop region; inspect the decomposer and resulting two layers before deciding whether object masks are wrong.

No exact duplicate Markdown was found among the 64 current internal Markdown files. Numbered docs such as `10`–`13` can share prefixes without being duplicate content; keep references intact.

## Current implementation / integration findings

| Priority | Finding | Evidence and effect | Recommended next action |
|---|---|---|---|
| High | Poster decomposer not connected to HTTP/UI | `core/poster_decomposer.py` has a pipeline, but no poster route/reference was found in `core/server.py` or `ui/app.js`; banner route exists. Poster capability may be callable only internally. | Trace desired UI flow, add an explicit route/UI integration task, then test input-to-PSD end to end. |
| High | QA badge may overstate visual quality | `core/qa_engine.py` derives technical/overall pass from structural checks while separately setting `visual_qc_status=PENDING_USER_PHOTOSHOP_REVIEW`; server maps `overall_passed` to `qa_passed`, and UI presents a generic `QA PASS` badge without the visual pending status. | Separate “Technical checks” and “Visual review pending” in API/UI before users rely on the badge. |
| High | Sample PSDs have known visual defects | Hera sheet shows smears/rectangular contamination around background/city, blurry midground/Polaroid; Melbourne sheet has faint/fragmented Ferris wheel and polygon road edge; Happy Week v002 has board/cloud fringe, blue badge fringe, text in cabin, and unreconstructed background. | Use these as explicit non-passing acceptance examples; inspect in Photoshop before any visual acceptance. |
| Medium | Version identity is inconsistent | `core/server.py` comments/print use v1.2, `/api/system` returns 1.5.0; V2 docs describe V1.6.0 and launch names V2. | Define one canonical build/version source and expose it consistently; keep historical algorithm labels separate. |
| Medium | Poster pipeline wiring gap is not caught by endpoint parity checks | UI literal API paths match server routes, but the missing poster path means route parity alone won't prove all modes are reachable. | Add a capability-to-route-to-UI integration table and acceptance test for every promised mode. |
| Medium | Default npm test command is a trap | `package.json` test script exits with “no test specified” despite Python test scripts. | Replace with a documented valid command after selecting the canonical Python suite. |
| Medium | OwlViT weights appear unused | Local OwlViT files are present/ignored, but the checked bridge, segmentation engine and server had no OwlViT references. | Confirm intentionally unused; if so, leave out of package and document, or wire it in as a separate task. |
| Medium | Visual status metadata varies by project | Happy Week and Hera reports identify visual review pending; legacy Melbourne report did not expose the same field. | Normalize QA report schema, preserving “unknown/pending” rather than inferring PASS. |
| Low | Root contains mixed historical prompt/audit docs | Root is crowded, but paths are referenced by the index/Git history. | Use this map and index; archive/rehome only after a path-reference audit and a dedicated migration task. |

## Project-level visual/QA state at audit time

| Project | Automated evidence | Visual evidence / status |
|---|---|---|
| `projects/happy_new_week_new_goals_20261126/` (v001) | QA report: technical checks true; 16 layers; Photoshop GUI false. | Layer extraction/background poor per sheet; not visually approved. |
| `projects/happy_new_week_new_goals_20261126_v002/` | QA report: technical checks true; 10 layers; Photoshop GUI false; composite preserves source. | Draft cutouts; fringe/contamination remain; not final or PASS. |
| `projects/hera_car_rental_v2_baseline/` | QA report: technical checks true; 29 layers; Photoshop GUI false. | User opened PSD in Photoshop and reported missing objects, dirty background, blur; explicitly not accepted. |
| `projects/melbourne_xpress_cabs/` | 39 layers; Photoshop GUI false; legacy `visual_qc_status` field absent/null. | Sheet shows fragmentation/road-edge concerns; no visual PASS. |

Technical “pass” describes the checks recorded in the QA report only. It does not certify object completeness, clean inpainting, sharpness, editability quality, or Photoshop compatibility in the GUI.

## Git and portability notes

- Git tracks 277 files. `projects/` contributes 135 tracked files, `exports/` 14, `models/` 12. `tests/output/` and `node_modules/` are not tracked.
- Some tracked project/export files are user-provided source images, cutouts, PSDs, and audit sheets. Since the repository was previously made public, verify licensing/privacy before future pushes. This audit did not publish anything.
- The LaMa ONNX weight is about 92.6 MB, below but near GitHub's 100 MB individual-file limit. A clone can still be substantial because the repository also tracks other model weights and PSDs.
- The local OwlViT weight is excluded by `.gitignore`; current code scan did not show a loader reference.
- `ai_providers.json` is tracked, while `settings.json` is not. Credential code uses Windows Credential Manager; this audit did not output or copy credential values. Continue to inspect secret changes before publishing.
- Local app binds to `127.0.0.1:8788`; this is a local UI/backend port. It does not mean the app is exposed to the internet.

## Checks performed and not performed

**Performed:** recursive file enumeration and SHA-256 comparison for 610 in-scope files; review of Git tracked counts/status; static Python AST parsing of 25 Python files; `node --check` on three key JS/MJS files; literal UI API-route comparison; metadata and visual-sheet spot checks of four project examples.

**Not performed:** Python regression/integration tests, clean-machine installation, comprehensive model-availability/offline check, full endpoint execution, Photoshop GUI check, or source-code changes. Do not report this audit as test-suite PASS.

## Suggested order for next engineering work

1. Make the end-to-end acceptance workflow explicit: reference in → editable object/background/text layers → PSD output → user Photoshop review; decide what counts as “object separated cleanly.”
2. Fix QA wording/status separation so technical checks cannot look like visual approval.
3. Wire poster decomposition through a route/UI or label it internal-only until integrated.
4. Establish deterministic fixtures for transparency, overlapping objects, text, occlusion/background fill and high-resolution inputs; avoid machine-specific fixture paths.
5. Normalize QA schema and version reporting; then run the targeted regression suite and visually inspect generated PSDs.

No cleanup, deletion, file move, code change, commit, or push was made during this audit.
