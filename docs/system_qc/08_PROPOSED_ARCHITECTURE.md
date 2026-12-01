# 08 — Proposed Architecture (No Code Changes Made)

## Constraints

Preserve A/B/C/D engines, current UI/project layout, `DesignDocument` 1.2, knowledge JSON, versioning and QA. Do not add parallel schema/workflow/approval/KB. Keep LOCAL_ONLY default. Draft PSD can export before visual approval under D-05.

## Target call graph

`UI wizard/editor → workflow API adapter → existing project/DesignDocument → brief/reference/brand analysis → reviewable Design Plan → user approval → mode adapter → existing engine → layer/provenance trace → QA → draft PSD → Photoshop review → revision-bound final approval`

## Component mapping

| Block | Reuse | Minimal extension |
|---|---|---|
| Orchestrator | `design_pipeline.py`, server routes, project manager | Persist stage/artifact; enforce valid transitions/gates; return state. No engine rewrite. |
| Knowledge | `KnowledgeBase`, JSON, standards Markdown | Provenance-aware Markdown retrieval/index within current subsystem, not parallel KB. |
| Design intelligence | Reference analyzer, brand helpers, Generate, DVF checks | Optional Blueprint/Plan artifact with confidence/evidence and user review. |
| Execution | Existing A/B/C/banner engines and poster code | Thin adapters map approved plan to inputs; record output layer IDs/deviations. |
| PSD | DesignDocument and bridge | Report editability/provenance; investigate Smart Object only after proof. |
| QC | qa_engine/qc_approval | Separate technical/visual/final states and category findings. |
| Project/history | Existing version/autosave routes | Bind plan/approval to revision; invalidate stale approvals. |
| UI | Existing wizard/editor/history/export | Add review panels; do not replace current UI. |

## Compatible optional data extension

Avoid parallel schema. After migration tests, add optional `workflow` (stage/timestamps/skips), `design_plan` (canvas/safe area/direction/regions/type/assets/order/effects/engine/acceptance/confidence/source), `approvals` (gate/status/reviewer/note/time/revision hash), `execution_trace` (requirement/action/layer IDs/warnings/deviations), and `qc_findings` (category/status/severity/evidence/layers/recommendation). Reuse existing `brand`, layer metadata, warnings, confidence and QA fields where safe. Old documents must load unchanged.

## Controlled repair

1. QA emits issue/evidence and target layers.
2. Proposer lists minimal action, side effects and confidence.
3. User accepts/edits/rejects; approved layers are protected absent renewed consent.
4. Save version before patch.
5. Execute through existing local engine where possible.
6. Rerun relevant and full technical QA; compare and retain rollback.

## Acceptance

Existing modes remain callable; old projects load/export; approved plan is demonstrably consumed; deviations traceable; gate state bound to revision; LOCAL_ONLY has no downloads; technical, Photoshop review and final approval never collapse to one PASS.
