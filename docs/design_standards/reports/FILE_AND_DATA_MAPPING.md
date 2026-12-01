# Mapping cấu trúc file và dữ liệu

**Nguyên tắc:** map nhóm logic chuẩn vào vị trí hiện tại; không đổi tên/di chuyển source.

| Nhóm logic | Path hiện có | Nội dung | Hành động |
|---|---|---|---|
| SYSTEM | `run_studio.py`, `settings.json`, `ai_providers.json`, `api_usage_log.json`, `.gitignore`, `core/server.py` | Launcher, local HTTP, config, provider mode/log. | DOCUMENT — ghi loopback/setup/local-only. |
| CORE | `core/`, `ui/` | 20 source files core, 3 UI files, modes A–D. | KEEP — bảo toàn. |
| MODELS | `models/lama/`, `models/hf_cache/`, `models/tessdata/` | LaMa, RMBG, DETR, OwlViT, SlimSAM, OCR data. | DOCUMENT — model manifest/hash/version/license sau audit. |
| KNOWLEDGE | `knowledge/knowledge_base.json`, `docs/`, `docs/external_refs/` | Runtime knowledge và technical refs. | KEEP + DOCUMENT — đánh dấu current/historical. |
| BRAND_PROFILES | `DesignDocument.brand`, `assets/`, `knowledge/` | Field/asset có thể chứa dữ liệu brand; chưa thấy registry chuẩn. | REVIEW — không tạo registry song song vội. |
| PROJECTS | `projects/<project_id>/` | input/source, layers, masks, text_refs, versions, DesignDocument, QA, PSD. | KEEP — manifest/mapping thay vì chuyển cây. |
| ASSET_LIBRARY | `assets/` | Fonts và assets/reference. | DOCUMENT — provenance/license khi kiểm kê asset. |
| PHOTOSHOP_BRIDGE | `core/psd_bridge.js` | `ag-psd`, group/mask/type/adjustment/effect serialization. | KEEP/EXTEND có scope và regression. |
| PROMPTS | Root prompt/spec files, `docs/AI_PHOTOSHOP_UPDATE_PROMPT.md`, external refs. | Nhiều mốc lịch sử khác nhau. | DOCUMENT — index theo trạng thái, không gom/move. |
| QC_REPORTS | `projects/*/qa_report.json`, layer/composite previews; `docs/design_standards/reports/` | Machine QC per project và audit tài liệu. | KEEP — status kỹ thuật tách visual/user approval. |
| EXPORTS | `projects/*/*.psd`, root `exports/` | PSD demo và export artifacts. | KEEP — version, không ghi đè source. |
| Tests | `tests/` | Regression/acceptance scripts, fixtures/output. | KEEP — chọn test theo task; không dọn tự động. |

## Map cây project tham khảo 01–10

| Giai đoạn logic | Path hiện tại |
|---|---|
| `01_INPUT` | `input_*`, `source_reference.png`, source metadata trong project |
| `02_ANALYSIS` | `design_document.json`, OCR/analysis metadata, `masks/` |
| `03_ART_DIRECTION` | Chưa có artifact brief chuẩn; notes/title không tương đương. |
| `04_ASSETS` | `layers/`, `text_refs/`, asset files; provenance một phần. |
| `05_COMPOSITION` | tọa độ/z-order/group trong DesignDocument + composite preview |
| `06_TYPOGRAPHY` | `text_refs/`, text data/layers |
| `07_PSD` | `<project_id>_studio.psd` |
| `08_PREVIEW` | `qa_composite.png`, audit sheets |
| `09_QC` | `qa_report.json`, status chờ người dùng |
| `10_FINAL` | Chưa có trạng thái final-approved chung; không phải mọi PSD đều final. |

Không tạo placeholder folders 01–10 cho mọi project; map dựa trên schema hiện có.
