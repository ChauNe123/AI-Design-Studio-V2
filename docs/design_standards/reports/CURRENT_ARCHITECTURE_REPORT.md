# Kiến trúc hiện tại — AI Design Studio V2

- **Ngày chụp:** 2026-11-26. **Phạm vi:** kiểm tra tĩnh source/docs; không chạy test hoặc mở PSD bằng Photoshop trong audit này.
- Kết luận chia rõ fact/assessment/unknown; runtime toàn hệ thống chưa được tái kiểm thử.

## Tóm tắt

V2 là app Windows local-first: Python backend + UI HTML/CSS/JS, image processing Python/OpenCV/Pillow/NumPy, Node bridge cho ONNX/PSD và model/cache local. `run_studio.py` đặt port 8788, URL `127.0.0.1`; `core/server.py:run_server` bind `ThreadingHTTPServer` vào `127.0.0.1`, nên đây là loopback, không phải public server. Launcher có thể mở Edge/Chrome app-window.

PSD hội tụ vào `DesignDocument` (`core/design_document.py`, schema `1.2.0`) rồi `core/psd_bridge.js`. `core/qa_engine.py:export_and_qa_all` chạy kiểm tra layer/composite, xuất PSD và đọc ngược bằng `ag-psd`; report tự đặt `visual_qc_status=PENDING_USER_PHOTOSHOP_REVIEW`. Binary validity không xác nhận chất lượng hình hay Photoshop GUI.

## Thành phần / bằng chứng

| Khối | Đường dẫn | Bằng chứng |
|---|---|---|
| Khởi chạy | `run_studio.py`, `launch_studio.bat`, `setup_home_pc.bat` | Python entry, port loopback, install/import checks. |
| Backend/UI | `core/server.py`, `ui/index.html`, `ui/app.js`, `ui/styles.css` | `StudioHandler`; routes redesign, retouch, banner, generate, variants, assets/settings/knowledge. |
| MODE A | `image_analyzer.py`, `semantic_analyzer.py`, `segmentation_engine.py`, `typography_engine.py` | Input quality, upscale, segmentation/OCR và layer document. |
| MODE B | `generate_engine.py`, `reference_analyzer.py`, `knowledge_base.py` | Palette/layout analysis, color harmony, layout variants/reference knowledge. |
| MODE C | `retouch_analyzer.py`, `effects_engine.py` | Product retouch, adjustment/effects data. |
| MODE D | `banner_decomposer.py`, `poster_decomposer.py`, `reconstruction_engine.py` | Decomposer banner/poster và inpaint. HTTP route hiện thấy cho banner; chưa thấy route riêng cho poster trong handler. |
| Schema/export | `design_document.py`, `psd_bridge.js` | Pixel, group, mask, text, adjustment/effect mapping. Không tìm thấy Smart Object serialization. |
| QA/history | `qa_engine.py`, `project_manager.py` | 3 tầng QA; versions JSON, autosave/recovery/restore/group ops. |
| Local AI/privacy | `ai_providers.py`, `ai_vision_bridge.mjs`, `credential_store.py` | `LOCAL_ONLY` mặc định và block cloud khi không bật HYBRID; tĩnh chưa chứng minh mọi call offline. |
| Models/data | `models/`, `assets/`, `knowledge/`, `docs/external_refs/` | Có ONNX/Tesseract/font/assets/knowledge; chưa thấy registry thống nhất cho model, brand và asset provenance. |

## Cấu trúc file thực tế

Các project nằm ở `projects/<project_id>/`; thực tế có input/source, `layers/`, `masks/`, `text_refs/`, `versions/`, `design_document.json`, QA PNG/JSON và PSD. Đây là cấu trúc đang dùng; không chuyển sang cây mẫu 01–10 chỉ để giống quy chuẩn.

## Inventory Markdown

Trước tích hợp: 43 file nội bộ (11 root + 32 `docs/`), bỏ `.git/` và `node_modules/`; 20 code files trực tiếp trong `core/`, 3 UI files, 5 test scripts chính. Sau tích hợp standards là 62 MD (12 root + 50 `docs/`); audit workspace bổ sung hai tài liệu nên snapshot hiện tại là **64 MD (12 root + 52 `docs/`)**. Số 71 trong index là inventory liên workspace cũ, không phải live V2.

## Chưa xác minh

- Không chạy test suite trong task này.
- Chưa kiểm thử setup từ máy sạch hoặc toàn bộ model availability/offline.
- Chưa mở PSD bằng Photoshop GUI trong audit này.
- Version string chưa thống nhất: comment `core/server.py` v1.2, `/api/system` trả 1.5.0, launcher tên V2, tài liệu còn mốc V1.6.0.
