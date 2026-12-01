# 09 — Implementation Roadmap (Approval Required)

Proposal only; the master prompt requires stopping before implementation.

## P0 — Trust, runtime and workflow status

**Problem/evidence:** Python unavailable in audit; status confusion risk; workflow helpers not integrated.  
**Likely files:** `INSTALL.md`, test configuration, `core/qa_engine.py`, `ui/app.js`, `ui/index.html`, then `core/design_pipeline.py`, `core/server.py`.  
**Preserve:** A/B/C/D, schema 1.2, project data, LOCAL_ONLY, draft PSD.  
**Change:** reproducible Python environment/test command; distinct technical/export/visual/final labels; optional stage persistence.  
**Side effects/risk:** old project cards may lack status; universal gates could block Mode A.  
**Tests:** clean env/API/backward compatibility/gate invalidation/regression in disposable output.  
**Acceptance:** documented test command runs; legacy docs load; draft PSD remains visually pending.  
**Rollback:** optional metadata and independent UI adapter; revert status display separately.

## P1 — Approved design plan/intelligence

**Problem/evidence:** Generate uses flat brief/presets; no reviewable plan consumed across modes.  
**Likely files:** `design_pipeline.py`, `brand_profile.py`, `reference_analyzer.py`, `server.py`, UI; `design_document.py` only if extension required.  
**Preserve:** Generate engine, JSON KB, routes and document.  
**Change:** normalize brief/unknown/conflict, create plan from existing analyzer/presets, preview and approve; adapter passes plan; trace deviations.  
**Risk:** overconstraint, schema drift, modes differ.  
**Tests:** plan-to-output mapping, A/C/D non-regression, reject/edit flow, confidence fixture.  
**Acceptance:** each requirement maps to layer/action or explicit unsupported state; gated execution waits for approval.  
**Rollback:** feature flag; retain legacy routes.

## P1 — Typography/reference QC

**Problem/evidence:** OCR/font/effect reconstruction is heuristic; no approved-copy spelling validation.  
**Likely files:** `typography_engine.py`, `qa_engine.py`, `reference_analyzer.py`, UI and fixtures.  
**Preserve:** Tesseract, fonts, source crops, TySh path.  
**Change:** separate raw OCR/approved copy; low-confidence/diacritic prompts; font candidate review; overflow/editability checks; evidence-backed blueprint.  
**Risk:** false positives and font differences across machines.  
**Tests:** Vietnamese/effects/mixed-language, missing fonts, Photoshop check.  
**Acceptance:** no silent OCR correction; exact copy checked against approved input; editability labeled accurately.  
**Rollback:** optional metadata; disable checker per mode.

## P2 — Markdown retrieval with provenance

**Problem/evidence:** JSON KB is consumed; Markdown standards are not.  
**Likely files:** `core/knowledge_base.py`, existing `knowledge/`, API/UI trace.  
**Preserve:** JSON KB/lesson routes.  
**Change:** deterministic chunks/index, contextual retrieval, source hash/heading trace.  
**Risk:** stale/noisy retrieval and duplicate rules.  
**Tests:** known query→expected chunk, rebuild on changes, offline/no unrelated context.  
**Acceptance:** every injected rule links to source/version; user can inspect.  
**Rollback:** retrieval feature flag; JSON unchanged.

## P2 — Visual QA and controlled repair

**Problem/evidence:** technical pass can coexist with defects; no repair loop.  
**Likely files:** `qa_engine.py`, `qc_approval.py`, UI, existing layer/reconstruction routes.  
**Preserve:** QA1/2/3, human Photoshop review, all engines.  
**Change:** category findings/evidence, mask/text checks, proposal-only repair, version checkpoint and re-QA.  
**Risk:** false positives, harm to accepted regions, compute cost.  
**Tests:** known defects, reject causes no mutation, target-only patch, rollback and PSD readback.  
**Acceptance:** consent/snapshot per repair; approved layers protected; statuses separate.  
**Rollback:** disable suggestion loop; manual editor/QA remain.

## P3 — PSD capability and offline health

**Problem/evidence:** no Smart Object proof; GUI compatibility/local inference not preflighted.  
**Likely files:** `psd_bridge.js`, `qa_engine.py`, health route/Settings UI, install docs.  
**Preserve:** ag-psd writer and model files.  
**Change:** editability classes, asset hashes, model/dependency readiness/fallback; Smart Object only after library+Photoshop roundtrip proof.  
**Risk:** PSD version differences and slower startup.  
**Tests:** missing/corrupt model, isolated-network inference, Photoshop opens representative PSD, asset integrity.  
**Acceptance:** no unsupported Smart Object claim; each mode readiness/fallback is visible.  
**Rollback:** current export retained; health additions are additive.

## Sequence and approval boundary

P0→P1 plan/review→P1 typography/reference→P2 retrieval→P2 QA repair→P3 PSD/offline. Establish representative fixtures and safe isolated test output first. Do not implement until user approves priorities/files; preserve offline-first and all modes.
