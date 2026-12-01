# 06 — PSD and Visual QA Audit

## PSD capabilities

`psd_bridge.js` uses ag-psd `writePsdBuffer` and `readPsd`. Source maps pixel data, groups, masks, blend/opacity, text (`TySh`), supported adjustments/effects. `run_qa_3_psd` checks readback dimensions, layer count, composite and layer buffers. It explicitly sets `photoshop_gui_verified=false`.

| Class | Status | Practical meaning |
|---|---|---|
| Pixel/raster | FOUND | Move/hide/edit pixels; not semantic/vector object. |
| Native Type | PARTIAL | Only suitable `text_data`; confirm font, lines, effects and visibility in Photoshop. |
| Adjustment | FOUND in code / NOT_TESTED now | GUI/version behavior not checked in this run. |
| Mask | FOUND in code / NOT_TESTED now | Binary/alignment checks do not establish visual quality. |
| AI reconstructed | PARTIAL | Synthesized raster, not recovered truth. |
| Smart Object | MISSING in audited bridge | No serializer found. |
| Photoshop compatibility | NOT_TESTED | ag-psd roundtrip is not Photoshop GUI evidence. |

## QA behavior and gaps

- QA1 inspects source/alpha/adjustment/mask and makes layer contact sheet.
- QA2 renders composite, checks holes/optional source MAE and heuristic hierarchy, negative-space and text contrast.
- QA3 exports/readbacks PSD and checks structural buffers/alignment.
- Report has technical status and `PENDING_USER_PHOTOSHOP_REVIEW`.
- Missing robust checks for overlap/occlusion, contamination/halos, safe area/crop, brand rules/copy, blur, lighting consistency and target-specific legibility.
- UI can still confuse status if generic “QA passed” badges are used; display technical, visual, export and final approval separately.
- No controlled repair loop or complete asset-hash manifest proven.

## Status contract proposal

Separate `technical_status` (NOT_RUN/PASS/FAIL/WARNING), `visual_review_status` (NOT_REVIEWED/CHANGES_REQUESTED/ACCEPTED_BY_USER), `export_status` (NOT_EXPORTED/DRAFT_EXPORTED/FAILED), `final_approval` (PENDING/USER_APPROVED/USER_REJECTED). Bind approvals to document revision/hash. Draft PSD before review remains allowed under D-05.

QC categories: brand, typography, composition, image, lighting/retouch, layer integrity and export. Each finding should include evidence, severity, recommendation and affected layer IDs.
