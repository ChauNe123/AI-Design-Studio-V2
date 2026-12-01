# AI Design Studio V2 — Workspace Map

**Purpose:** quick orientation for a new developer or AI agent. This file is a map, not a claim that every listed capability is complete. Source code, project artifacts, and tests remain the evidence.

## Product in one sentence

A Windows-local design assistant that accepts PNG/JPG references, analyzes and separates visual elements, reconstructs backgrounds, organizes work in a `DesignDocument`, exports layered PSD, and leaves final visual approval to the user in Photoshop.

## Start here, with low token use

1. Read root `AGENTS.md` for operating rules and safety.
2. Read root `PROJECT.md` for current status and blockers.
3. Read `DECISIONS.md` only for architecture, PSD, AI model, or QC workflow tasks.
4. Find a module in root `PROJECT_DOC_INDEX.md`; open only the relevant report and 1–2 source files.
5. Read this map only when onboarding or finding a project path. Read `PROJECT_HEALTH_AND_DUPLICATES.md` and `FILE_INVENTORY.csv` only for audit/inventory work.

`TASK_LOG.md` is history; do not load it unless the change history matters.

## Runtime path

```text
PNG/JPG input
  → local Windows UI (ui/)
  → Python HTTP backend (run_studio.py → core/server.py, loopback 127.0.0.1:8788)
  → mode-specific analysis / segmentation / reconstruction
  → DesignDocument JSON
  → QA + PSD bridge (core/psd_bridge.js / ag-psd)
  → layered PSD + QA artifacts
  → user opens PSD in Adobe Photoshop and performs visual QC
```

The loopback port is the local UI/backend connection; it is not by itself a public website or a remotely hosted server. Do not infer offline operation for every call from the architecture description; verify relevant model and provider paths for each task.

## Directory map

| Path | Role | What an AI should inspect |
|---|---|---|
| `core/` | Python workflows, HTTP routes, QA, project state, Node bridges | Only modules on the task's direct execution path |
| `ui/` | HTML/CSS/JS local interface | UI file plus its matching backend route |
| `models/` | Local ONNX and model weights/cache | Model metadata and actual loader; don't read binary weights into context |
| `assets/` | Fonts, logos, and shared image assets | Specific asset or asset directory used by the task |
| `knowledge/` | Design knowledge data | Relevant JSON/data entry and its loader |
| `projects/<id>/` | Per-image input, layers, masks, document JSON, QA, versions, PSD | Current version's document, QA report and selected layer/artifact images |
| `exports/` | Selected demonstration PSDs and QA exports | Confirm whether each is authoritative or a copied deliverable |
| `tests/fixtures/` | Test inputs | Relevant fixture and test script |
| `tests/output/` | Generated local test artifacts; ignored by Git | Compare against fixture only for a test investigation |
| `docs/design_standards/` | Standards copies and current implementation/risk reports | Read the navigation file then the one relevant report |
| `docs/external_refs/` | Detailed source/reference documents | Open only when a specific task needs that reference |
| `docs/workspace/` | Workspace map, audit, and inventory | Not part of runtime; consult only when needed |
| `.git/`, `node_modules/`, `__pycache__/` | Git internals, installed JavaScript dependencies, Python bytecode | Excluded from the human-oriented inventory; do not inspect wholesale |

## Mode names (navigation only)

- **A — Redesign/decompose:** input/semantic analysis, segmentation and typography; inspect `core/image_analyzer.py`, `core/semantic_analyzer.py`, `core/segmentation_engine.py`, `core/typography_engine.py` as relevant.
- **B — Layout generation:** layout and design knowledge; inspect `core/generate_engine.py`, `core/reference_analyzer.py`, `core/knowledge_base.py`.
- **C — Product retouch:** inspect `core/retouch_analyzer.py`, `core/effects_engine.py` and PSD mapping.
- **D — Banner/poster:** inspect `core/banner_decomposer.py`, `core/poster_decomposer.py`, `core/reconstruction_engine.py` and their registered API/UI paths. A module existing does not prove that it is wired into the app.

## Project data conventions

The existing project directories are the actual runtime convention. Typical contents include source/reference images, `layers/`, `masks/`, `text_refs/`, `versions/`, `design_document.json`, QA sheets/reports, and PSD. Some projects differ; confirm on disk instead of assuming every folder has all of these. Keep versions separate and preserve the source image. Do not move or rename project files without checking path references and receiving a task that calls for it.

## Trust and quality rules

- Static schema/PSD checks are technical evidence, not design approval.
- A report marked `PENDING_USER_PHOTOSHOP_REVIEW` is not a visual PASS.
- Don't claim model-backed super-resolution, clean object extraction, full offline capability, or an integrated mode based on a filename or product target alone; trace the code path and artifact.
- Local-first: work in `D:\AI_Design_Studio_V2`; do not push or sync GitHub unless requested.
- Refer to `PROJECT_HEALTH_AND_DUPLICATES.md` for known integration issues and snapshot scope.
