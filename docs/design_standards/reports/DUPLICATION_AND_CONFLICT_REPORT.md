# Trùng lặp, mâu thuẫn và lỗi tài liệu

**Ngày snapshot:** 2026-11-26. Không rename/xóa tài liệu lịch sử.

## Trùng lặp kiểm tra bằng hash

- 43 MD nội bộ V2 trước tích hợp, loại `.git/` và `node_modules/`: **không có file trùng byte-for-byte** theo SHA-256.
- Có 2 README cùng hash trong nested `node_modules/onnxruntime-common`; dependency vendor, không phải docs sản phẩm.
- Có chủ đề lịch sử giao nhau, nhưng không đồng nghĩa nội dung giống hệt.

## Vấn đề đã xác minh

| Vấn đề | Bằng chứng | Phân loại / xử lý |
|---|---|---|
| Index count stale | `PROJECT_DOC_INDEX.md` ghi 71 file từ 3 workspace cũ và V2 33+5; live V2 trước tích hợp có 43 (11 root +32 docs). | CONFLICT — thêm live snapshot, giữ 71 là historical. |
| README thiếu target install | `README.md` link `INSTALL.md`, file chưa tồn tại lúc audit. | MISSING — đã thêm hướng dẫn từ `setup_home_pc.bat`, `requirements.txt`, `package.json`. |
| `docs/` numbering 10–13 lặp | Cặp 10/11/12/13 có tên/nội dung khác nhau. | ORGANIZATION — giữ tên/link, index điều hướng. |
| App version lệch | `core/server.py` docstring v1.2; `/api/system` trả 1.5.0; launcher V2; docs có V1.6.0. | CONFLICT — ghi nhận, không sửa source trong task docs. |
| Historical QA wording rộng | Docs cũ ghi QA pass; `deep_audit_v15...` ghi lỗi trực quan; `qa_engine.py` trả visual pending. | CONFLICT — tách binary/visual/user approval. |
| LaMa status cũ | `docs/18_LIMITATIONS_AND_TRUTH_TABLE.md` là tài liệu thời v1.2; hiện code/model LaMa có ở `core/reconstruction_engine.py`, `models/lama/`. | HISTORICAL — source hiện là evidence implementation, output vẫn cần QC. |
| D-04 zero-defect wording | `DECISIONS.md` coi không thủng/100% là target; các demo gần đây người dùng đánh giá chưa đạt. | RISK — giữ quyết định user; không được diễn dịch thành guarantee đạt thực tế. |
| MODE D API | `core/server.py` có `/api/banner_decompose`; chưa thấy route poster riêng trong handler. | PARTIAL/UNKNOWN — không kết luận poster CLI thiếu. |
| Smart Objects | Bridge có pixel/mask/text/adjustment/effect; không thấy Smart Object serialization. | PARTIAL — gọi đúng loại layer. |

## Xử lý theo mức

1. Index/README/install/điều hướng chuẩn đã cập nhật.
2. Changelog cũ giữ nguyên và xem như lịch sử.
3. Version endpoint, poster route, D-04 semantics chỉ xử lý trong code/decision task riêng.
