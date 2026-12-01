# 05 — Knowledge and Offline Audit

## Knowledge flow found

`knowledge/knowledge_base.json`→`KnowledgeBase.load()`→`query_for_brief(industry, brand_id)`→Generate route→`run_generate(knowledge_ctx)`. It returns an industry style, matching brand, principles, color psychology and QA lessons. UI/API supports fetching KB, adding a lesson, and analyzing/saving a reference. This confirms Mode B consumes selected JSON knowledge.

## Markdown retrieval

**MISSING** automated Markdown discover/parse/chunk/metadata/index/retrieve/inject/trace. Standards docs exist for people, but runtime Generate context comes from JSON. Do not describe current system as Markdown RAG.

Proposal: index approved standards and selected references within existing knowledge subsystem; keep file/heading/hash provenance; begin with deterministic keyword/BM25 if offline/dependency constraints favor it; inject relevant chunks only; record source IDs and index version in project trace; rebuild stale index. Avoid parallel KB.

## Local inventory

| Component | Evidence | Status |
|---|---|---|
| RMBG-1.4 | Quantized ONNX present; bridge uses local model cache. | FOUND / inference NOT_TESTED. |
| SlimSAM | Encoder/decoder ONNX present. | FOUND / inference NOT_TESTED. |
| DETR | Config/ONNX present. | Project notes say not connected to primary flow. |
| LaMa | ONNX file present; reconstruction engine references local model. | FOUND / inference NOT_TESTED. |
| OCR | `vie/eng.traineddata`, tesseract.js present. | FOUND / OCR not run. LOCAL_ONLY refuses remote language download if missing. |
| Python | requirements file present. | Runtime unavailable; imports/tests NOT_TESTED. |
| Node | v24.18.0, npm 11.16.0; relevant node_modules present. | Presence only, no inference. |
| Embedding/vector index | None found in audited paths. | MISSING for Markdown retrieval. |

## Privacy/network

Provider defaults to LOCAL_ONLY. Vision bridge sets `allowRemoteModels=false` in that mode and fails closed if config cannot be parsed. OCR requires local language data. Cloud inpaint requires HYBRID, enabled provider, explicit user confirmation, budget and credentials. Provider connection test calls external endpoints when invoked. No network capture or isolated offline run was performed; whole-app offline reliability is therefore NOT_TESTED.

## Preflight proposal

Health view should report runtime/package versions, model path/hash/load status, tessdata languages, policy, per-mode readiness, fallback used and actionable missing dependency/model message. Verify in network-isolated run that no hidden downloads occur.
