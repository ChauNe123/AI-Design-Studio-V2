# 02 — Design Intelligence Gap Analysis

Current V2 has useful CV heuristics and procedural layouts, but not a general design-thinking agent.

| Capability | Status | Evidence | Gap/cause |
|---|---|---|---|
| Normalize goal/audience/channel/constraints | PARTIAL | Generate form has copy/canvas/industry/colors/assets; `create_project_brief` helper. | Main route does not use Project Brief; no conflict resolution or missing-field dialogue. |
| Choose Mode A/B/C/D | MISSING in orchestrator | User selects mode through UI actions. | No central task classifier/engine selector. |
| Explain design decisions | PARTIAL | Generate notes include preset/layout/hierarchy rationale. | Not a persisted, reviewable plan tied to output evidence. |
| Compare concepts | PARTIAL | Generate variants changes layout preset. | No approved art direction grounding or feedback loop. |
| Understand reference intent | PARTIAL | Palette, grid energy, focal region, whitespace and simple light/mood heuristics. | Not robust semantic interpretation of brand, imagery, typographic language or intent. |
| Brand reasoning | PARTIAL | JSON KB brand record/rules; brand profile helper. | No integrated versioned/approved canonical profile or robust conflict resolution. |
| Plan constraints | PARTIAL | Generate has layout zones/font ratios; document stores output geometry. | No common safe area/regions/order/acceptance plan read by every mode. |
| Execute plan | PARTIAL | Mode B consumes flat brief; modes execute own pipelines. | No trace mapping plan requirements to engine actions/layer IDs. |
| Detect design defects | PARTIAL | QA checks structure and several DVF heuristics. | No independent semantic critique for copy, overlap, crop, brand and channel readability. |
| Controlled repair loop | MISSING | Manual editor and versioning exist. | No defect→recommendation→approved constrained patch→re-QA workflow. |
| Confidence/uncertainty | PARTIAL | Layer/semantic structures have confidence and warnings. | Calibration/threshold/human routing inconsistent. |
| Offline capability health | PARTIAL | LOCAL_ONLY guards and local assets. | No proven per-mode preflight; offline execution not tested. |

## Why output quality varies

1. Flattened images discard object/layer semantics; masks infer boundaries from pixels.
2. Occluded pixels have no ground truth; inpainting synthesizes plausible, not necessarily true, content.
3. OCR extracts strings/boxes; recovering font, tracking, perspective, outline and 3D treatment is a separate inverse-rendering problem.
4. Reference analysis uses mostly color/edge statistics; it can borrow palette/layout cues without understanding communicative intent.
5. Fixed placement rules cannot adapt to every canvas and asset silhouette.
6. Technical QA can pass structurally valid files despite defects noticed by humans; demo notes record this gap.

## Incremental capability proposal

- Normalize brief using existing document/brand helpers; report unknown/conflicting fields rather than inventing claims.
- Build a Reference Blueprint from existing analyzer/OCR/font findings with learn/avoid, confidence and evidence regions; require review.
- Store a Design Plan as compatible optional metadata and map requirements to output layers/engine actions.
- Add bounded repair suggestions with severity, evidence, target layer IDs, proposed action and confidence; execute only after user approval and create a version.
- Report model health/fallback and confidence so degraded operation is visible.
