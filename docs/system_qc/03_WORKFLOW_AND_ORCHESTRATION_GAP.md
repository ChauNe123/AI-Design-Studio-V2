# 03 — Workflow and Orchestration Gap

## Current call paths

- Generate: form→`/api/generate`→`kb.query_for_brief`→flat brief→`run_generate`→document/version→`export_and_qa_all`.
- Variants: form→`/api/generate_variants`→`generate_layout_variants`→QA/export each.
- Redesign: upload→`/api/redesign`→semantic or standard engine→QA/export.
- Retouch: action→`/api/retouch`→retouch engine→QA/export.
- Banner: action→`/api/banner_decompose`→banner engine→QA/export.
- Edit: editor→segment/reconstruct/layer/group/save routes→version/re-export.

## Stage status

| Stage | Current state | Status / missing control |
|---|---|---|
| Brief | Mode-specific forms/API | PARTIAL: not normalized across modes; no full constraint validation. |
| Reference | Analyzer route and optional Generate references | PARTIAL: no reviewed learn/avoid blueprint gate. |
| Brand/content | KB brand lookup and helper schemas | PARTIAL: no integrated canonical profile, mandatory/forbidden copy UI. |
| Art direction | Presets and helper object | PARTIAL: no persisted concept proposal/approval. |
| Layout/type plan | Generate constants and output geometry | PARTIAL: no preview plan consumed across A–D. |
| Pre-build approval | No call chain found | MISSING. |
| Execution | Existing routes invoke engines | FOUND; no orchestration trace. |
| Visual QA/revision | Heuristics and manual editor | PARTIAL; no bounded repair loop. |
| PSD export | Triggered after processing and editor actions | FOUND; draft export is allowed by D-05. |
| Technical QA | QA1/2/3 | FOUND/PARTIAL; category coverage incomplete. |
| Photoshop review | Open path and pending status | PARTIAL; human step, no persisted review evidence. |
| Final approval | Helper can record status | PARTIAL; not connected to UI/API; export not gated. |

## Helper-level facts

`design_pipeline.py` lists 12 stages, creates a manifest, packages copy fields, creates an Art Direction object and records completion. `advance_stage()` does not enforce order or gate state. `init_project_manifest()` is not called by current route flow. `qc_approval.py` initializes G01–G08 and changes in-memory status, but server/UI do not call it. These modules are helpers, not a live approval workflow.

## Recommended wiring

Use existing helpers/document: intake adapter→reference/brand/content artifacts→reviewable direction/layout→user approval→thin adapters to existing engines→layer/warning/confidence trace→technical QA→draft PSD→human Photoshop review→revision-bound final approval. Keep draft PSD available under D-05. User revisions create snapshots and target only selected layers.

## Risks and acceptance

- Gates must be mode-specific or explicitly skipped to avoid blocking simple Mode A work.
- Optional metadata must preserve old document compatibility.
- Approval binds to reviewed plan/document revision; edits invalidate stale approval.
- Test: unapproved plan cannot start gated Generate; approved plan trace maps to layers; edits invalidate relevant approvals; draft export remains distinct from final approval.
