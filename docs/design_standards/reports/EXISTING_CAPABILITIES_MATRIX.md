# Ma trận năng lực hiện có

**Ngày:** 2026-11-26 · **Căn cứ:** source tĩnh và artifact gần đây; chưa chạy regression trong audit.
`EXISTS` có implementation; `PARTIAL` mới có một phần/thiếu xác minh; `MISSING` chưa thấy; `UNKNOWN` thiếu bằng chứng. Không suy luận từ tên module.

| Năng lực | Trạng thái | Bằng chứng | Giới hạn / hướng xử lý |
|---|---|---|---|
| A Reference analysis | PARTIAL | `reference_analyzer.py:analyze_reference_image` có K-means palette, Sobel/grid, mood/layout/light heuristics. | Chưa là design brief/ngữ nghĩa có confidence. |
| B OCR/text regions | PARTIAL | `typography_engine.py:run_vietnamese_ocr`, `extract_typography_objects`; Tesseract. | OCR thực tế sai/thiếu ở Happy Week v001; cần confidence/review. |
| C Typography style | PARTIAL | `analyze_text_line_appearance` và bbox routines. | Ước lượng raster, không chứng minh đúng font gốc. |
| D Font availability/match | PARTIAL | `list_local_fonts`, `match_local_font`, `assets/fonts/`. | Candidate match; thiếu xác minh từng layer trong Photoshop. |
| E Typography hierarchy | PARTIAL | Heuristic trong `qa_engine.py`, knowledge/Mode B. | Không thay duyệt mắt; chưa bao phủ mọi canvas. |
| F Typography transfer | PARTIAL | Text rendering ở `generate_engine.py`, `typography_engine.py`. | Thiếu approval pipeline từ reference principles đến output. |
| G Brand profile | PARTIAL | `DesignDocument.brand`, assets/knowledge. | Chưa có profile schema/version/official source/approval thống nhất. |
| H Project brief/content | PARTIAL | API input/title; document notes/brand/OCR. | Thiếu contract audience/channel/mandatory/forbidden copy/CTA/ref roles. |
| I Art direction | PARTIAL | Style presets và `generate_layout_variants`. | Không thấy persisted concept brief + user approval. |
| J Layout planning | PARTIAL | Mode B variants, DesignDocument tọa độ/z-order. | Chưa có DesignPlan xuyên A–D kèm provenance/approval. |
| K Asset extraction/reconstruction | PARTIAL | RMBG/SlimSAM/DETR, segmentation, reconstruction, banner/poster engines. | Happy Week/Hera QC có mask/background defects; không guarantee amodal completion. |
| L Lighting/compositing | PARTIAL | `effects_engine.py`, `retouch_analyzer.py`, reconstruction. | Kết quả phụ thuộc input; cần quality checks theo ảnh. |
| M Photoshop bridge | EXISTS (binary writer) | `psd_bridge.js`, `ag-psd`; recent PSD round-trip. | Không đồng nghĩa Photoshop plugin/GUI automation. |
| N Editable Type Layers | PARTIAL | Bridge gán `psdLayer.text` khi có `text_data` (`TySh`). | Chỉ data thật có TySh; OCR/raster cutout không phải native type. |
| O Native adjustments | EXISTS (implementation) | `mapAdjustmentData` trong `psd_bridge.js`; adjustment artifacts. | Mọi adjustment/version PS chưa GUI-verified. |
| P Smart Objects/masks | PARTIAL | Layer masks hỗ trợ; không thấy Smart Object serialization. | Không gọi pixel layer là Smart Object. |
| Q Photoshop validation | PARTIAL | `qa_engine.py:run_qa_3_psd` decode/readback `ag-psd`. | `photoshop_gui_verified=false`; cần user mở PSD. |
| R QC/approval gates | PARTIAL | QA report `PENDING_USER_PHOTOSHOP_REVIEW`, D-05. | Chưa thấy persistent G01–G08/user approval state. |
| S File organization | PARTIAL | `projects/<id>/`, `project_manager.py`. | Khác cây mẫu nhưng đang hoạt động; manifest/inventory stale. |
| T Versioning/provenance | PARTIAL | versions/autosave; schema source/original/metadata/confidence. | Chưa có central license/created-by/approval registry đầy đủ. |

## Bằng chứng chất lượng thực tế

`projects/happy_new_week_new_goals_20261126_v002/qa_report.json` ghi schema/binary pass và composite khớp source; visual status vẫn pending. Layer sheet cho thấy một số cạnh còn dính nền. Machine pass không tương đương design pass.
