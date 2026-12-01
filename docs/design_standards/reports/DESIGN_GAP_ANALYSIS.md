# Khoảng trống Design System

**Mục tiêu người dùng:** nạp JPG/PNG cục bộ, tách object/chữ/nền thành PSD chỉnh sửa được; người dùng mở Photoshop để QC. Giữ Modes A–D và local-first.

| Ưu tiên | Khoảng trống | Evidence/tác động | Hướng nhỏ nhất |
|---|---|---|---|
| P0 | Tách technical QA khỏi visual acceptance | `qa_engine` kiểm schema/layer/composite/binary; Happy Week v002 còn lỗi cạnh dù technical pass. | Chuẩn hóa status/report; chỉ sửa schema/UI theo task riêng. |
| P0 | Per-object segmentation QC | `segmentation_engine.py` có mask quality; Happy Week/Hera artifacts vẫn có sai mask/background. | Tạo fixture + region-level checks; không PASS theo alpha coverage. |
| P0 | Safe background fallback | LaMa/PDE có trong `reconstruction_engine.py`, nhưng inpaint vùng poster đã làm lem chữ/horizon. | Cho phép reject BG, giữ original, chỉ xuất warning/fallback khi nền lỗi. |
| P1 | Project brief/content contract | API/title/OCR không biểu diễn đầy đủ audience/channel/mandatory/forbidden copy/CTA. | Thiết kế adapter/schema tương thích trước khi code. |
| P1 | Typography-first workflow | OCR/font matching/TySh có; confidence/line-level style/font validation yếu. | Ghi confidence, giữ source raster, phân biệt editable và raster. |
| P1 | Art direction & design plan approval | Có layout variants/reference heuristics, chưa thấy brief/concept persisted + approval. | Define optional plan, approval trước production khi phù hợp. |
| P1 | Brand profile | `brand` field/assets có, chưa có canonical profile schema/version/official source. | Tận dụng schema hiện tại; review mẫu trước khi tạo registry. |
| P1 | Photoshop GUI acceptance | `ag-psd` readback không phải Photoshop GUI. | Technical/visual/user statuses riêng; user mở/toggle file. |
| P2 | Asset provenance | source/original/metadata/confidence có; license/version/approval registry chưa đầy đủ. | Extend metadata/manifest sau khi thống nhất. |
| P2 | Smart Objects | Bridge serializes pixel/type/adjustment/mask/effects, không thấy Smart Object. | Không giả mạo; khảo sát thư viện/API trước. |
| P2 | Docs/version inventory | numbering 10–13 lặp, index stale, server version string lệch, README thiếu INSTALL. | Tài liệu/index/install đã xử lý; source version còn scope riêng. |
| P2 | Resolution policy | `inspect_input_quality` đo blur/resolution; upscaler hiện Lanczos/bilateral/unsharp; `dedicated_sr_model_installed=False`. | Ghi rõ resampling khác AI super-resolution, so sánh trực quan. |

## Tiêu chí sản phẩm mục tiêu (đề xuất)

Giữ source bất biến; object được yêu cầu có mask riêng/tên rõ; vùng bị che hoặc không chắc phải gắn cảnh báo; background đã qua visual check hoặc bị từ chối; text raster và native type phân biệt; ghi đúng resolution/profile; PSD binary và user visual approval là hai trạng thái độc lập. Lỗi trọng yếu không được bù bằng điểm trung bình.

Đây là target đề xuất, không phải tuyên bố MODE A hiện đã đạt.
