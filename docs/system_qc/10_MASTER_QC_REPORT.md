# 10 — Master QC Report

**Audit date:** 2026-11-27. **Disposition:** Phases 1–4 reports complete; stopped at Phase 5. No source/config/dependency/model changes made.

## Required answers

1. **What works today?** Local UI with source call chains for redesign/decomposition, procedural brief-based generation/variants, product retouch, banner decomposition, interactive segmentation/reconstruction, layer editor, project history/autosave, JSON KB and multilayer PSD export/readback.
2. **What is paper-only/unwired?** Full 12-stage orchestrator, persistent G01–G08 workflow, canonical Brand Profile workflow, common Design Plan, Markdown RAG, controlled AI repair loop and separate poster route. Helpers/docs alone do not prove workflows.
3. **Why is quality unstable?** Flattened-image ambiguity, mask/model errors, OCR/font inverse-rendering limits, unknowable occlusion, template specialization, QA narrower than visual acceptance. Project records contain imperfect results.
4. **Missing design reasoning?** Brief/brand conflict reasoning, reference intent, explained concepts, mode selection, plan constraints, confidence/provenance, critique tied to output elements.
5. **Typography/reference upgrades?** Separate OCR from approved text; store confidence/role/style/font/effects; validate Vietnamese copy/fit; evidence-backed learn/avoid Reference Blueprint with review.
6. **How ensure plan execution?** Persist compatible plan; require approval; adapter maps plan items to engine args/layer IDs; trace deviation and test mapping.
7. **How safe self-QC/repair?** Category/severity/evidence; bounded layer patch suggestion; user accepts; snapshot; preserve approved layers; rerun checks; visual review stays human.
8. **Editable PSD?** Classify native type/raster/reconstructed/adjustment/mask; retain provenance; test ag-psd and Photoshop; do not promise Smart Objects without evidence.
9. **Is KB used?** Yes, JSON KB is queried for Mode B and context passed to `run_generate`. No evidence Markdown is automatically indexed/retrieved/injected/traced.
10. **Offline level?** LOCAL_ONLY guards and local model/data exist. Whole-app offline operation NOT_TESTED; file presence is not inference proof. Explicit connection diagnostic can use network.
11. **Safe order?** P0 runtime/status/contracts; P1 plan and review/typography/reference; P2 provenance-aware retrieval and repair; P3 PSD/offline preflight. Preserve engines.

## Qualitative status summary

- **FOUND:** major A/B/C/banner routes, editor, DesignDocument, JSON KB lookup, PSD writer/technical QA, privacy controls.
- **PARTIAL:** OCR/font/reference, retouch quality, visual QA, native text coverage, project workflow helpers, model readiness.
- **MISSING/unwired:** full orchestrator, persistent approval UI, Markdown retrieval, bounded repair loop, poster route, Smart Object serializer.
- **NOT_TESTED:** Python regression/runtime, model inference, browser E2E, current PSD export/readback, Photoshop GUI, network-isolated run.
- **BROKEN:** none newly confirmed by executable runtime test; this is not proof of no bugs.

## Deliverables

See `00_EXECUTIVE_SUMMARY.md` through `09_IMPLEMENTATION_ROADMAP.md` for all ten requested subreports.

## Limitations and stop

Python alias unavailable; no tests run. No Photoshop GUI, model inference or isolated-network test. Findings derive from source call chains and existing records; no PASS was assigned to unexecuted tests. Git had extensive pre-existing dirty state; this audit only adds `docs/system_qc/`.

Per master prompt, Phase 5 is the stopping point. **No source implementation, package install, model download, configuration change or publication was performed. Await user approval.**
