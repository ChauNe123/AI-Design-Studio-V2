# 01 — Existing Capabilities Audit

**Status:** FOUND, PARTIAL, MISSING, BROKEN, NOT_TESTED, BLOCKED. Static presence is not runtime proof.

| Area | Status | Evidence/call chain | Scope and limit |
|---|---|---|---|
| Launcher/backend | FOUND / NOT_TESTED | `run_studio.py`→`core.server.run_server`; loopback 8788. | Python app not launched in audit. |
| UI | FOUND | `ui/index.html`, `ui/app.js`: Dashboard, Redesign, Generate, Editor, Assets, Knowledge, History, Export, Settings. | Retouch/banner actions are exposed; no separate poster workflow view. |
| Mode A standard | FOUND / NOT_TESTED | UI→`/api/redesign`→`run_redesign`→QA/export. | Dynamic decomposition; quality varies. |
| Mode A semantic | FOUND / NOT_TESTED | `/api/redesign`→`run_semantic_redesign`, RMBG/OCR options. | Mask/OCR/semantic output needs review; defects documented. |
| Interactive segmentation | FOUND / NOT_TESTED | Editor→`/segment`→SlimSAM/GrabCut→mask/layer. | Helps select object; no clean-edge guarantee. |
| Reconstruction | FOUND / NOT_TESTED | Editor→`/reconstruct`→`reconstruct_region`. | Inpaint can damage text/horizon; hidden original pixels unknown. |
| Mode B Generate | FOUND / NOT_TESTED | `/api/generate`→KB query→`run_generate`→QA/export. | Procedural preset/layout generation from supplied copy/assets; not general image generation. |
| Variants | FOUND / NOT_TESTED | `/api/generate_variants`→`generate_layout_variants`→QA. | Runtime not executed. |
| Reference analysis | FOUND / NOT_TESTED | Knowledge UI→`/api/knowledge/analyze_reference`→`analyze_reference_image`; Generate can analyze supplied refs. | Palette/edge-grid/focal/whitespace/mood heuristics; not deep intent understanding. |
| Mode C retouch | FOUND / NOT_TESTED | `/api/retouch`→`run_product_retouch_pipeline`→QA/export. | Source builds 18-layer adjustment architecture; output quality not proven per input. |
| Banner decomposer | FOUND / NOT_TESTED | UI→`/api/banner_decompose`→banner pipeline→QA/export. | Specialized, not universal. |
| Poster decomposer | PARTIAL; route MISSING | `poster_decomposer.py` exists; no server import/route found. | Backend code without confirmed UI/API entry. |
| OCR/typography | PARTIAL / NOT_TESTED | `typography_engine.py`: OCR, bbox/style estimates, font scan/match/render. | OCR accuracy differs from reconstruction; font match explicitly approximate. |
| JSON knowledge | FOUND | `/api/knowledge`; Generate calls `kb.query_for_brief(industry, brand_id)`. | Returns style/brand/principles/color/QA lessons. Not Markdown RAG. |
| Markdown retrieval | MISSING | Standards docs exist; no indexing/retrieval consumer found. | Not automatically injected into engine context. |
| Pipeline helpers | PARTIAL | `design_pipeline.py`: 12 stages, manifest, content split, art direction. | No UI/server call; stage advance does not enforce gates. |
| Brand profile | PARTIAL | `brand_profile.py`: profiles/briefs/UNKNOWN/conflict helper. | Not integrated into Generate flow; conflict match is substring heuristic. |
| Approval helpers | PARTIAL | `qc_approval.py`: G01–G08 helpers and QC items. | No app integration/persistence found. |
| DesignDocument | FOUND | `design_document.py`, schema 1.2.0, migrate/validate/save/load. | Canvas, layers, text, mask, adjustment/effects, provenance hints, confidence/warnings, brand/QA. Version separate; no canonical plan/approval at top level. |
| Layer editor | FOUND / NOT_TESTED | Move, segment, reconstruct, text/properties, groups, z-order, undo/redo. | Browser E2E not run. |
| History/autosave | FOUND / NOT_TESTED | `project_manager.py`, autosave/recovery/restore routes. | Document snapshots, not proven immutable asset archive. |
| PSD export | FOUND / NOT_TESTED | QA→Node `psd_bridge.js`/ag-psd. | Historical artifacts noted; not rerun in this audit. |
| PSD editability | PARTIAL | Pixel/group/mask/text TySh/adjustment/effect mapping. | No Smart Object serializer found; Photoshop GUI needed. |
| Technical QA | FOUND / PARTIAL | QA1 layer, QA2 composite + hierarchy/space/contrast heuristics, QA3 PSD readback. | Technical pass can coexist with visual defects. |
| Photoshop GUI QC | NOT_TESTED / human | QA explicitly reports `photoshop_gui_verified=false`, visual review pending. | ag-psd readback is not Photoshop proof. |
| Local models/deps | FOUND / NOT_TESTED | ONNX/tessdata/Node packages present by filesystem check. | Presence does not prove model loading/inference. |
| Cloud privacy | FOUND / NOT_TESTED | LOCAL_ONLY guards; cloud requires HYBRID, enable, consent, budget/key. | No network tests run; connection test itself is networked. |
| Full Photoshop automation | MISSING | Open-Photoshop route + PSD writer. | No verified GUI editing automation. |

## Git baseline

At audit start `git status --short` showed numerous pre-existing modified/deleted/untracked files including `core/server.py`, project artifacts and docs. They are not attributable to this audit. Only this requested report directory is added; no source file was changed.
