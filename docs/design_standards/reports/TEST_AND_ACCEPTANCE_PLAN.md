# Kế hoạch test và nghiệm thu

**Trạng thái task audit:** test chưa chạy; không sửa code. Tiêu chí dưới đây dành cho task triển khai sau.

## Quality gates

| Gate | Kiểm tra | Evidence | Quyền duyệt |
|---|---|---|---|
| Input | định dạng, kích thước/aspect, blur/compression, source immutable | quality report/hash | auto đo, user chọn khi mơ hồ |
| Brief/text | OCR confidence, copy bắt buộc/cấm đổi, brand/reference role | analysis/brief | user xác nhận nếu mơ hồ |
| Segmentation | object mask/cutout, edge, holes, missed items, occlusion | layer sheet/per-object report | agent báo lỗi; user quyết định |
| Background/composite | ghost/blur/repeat, seams/grain, overlap/depth | background + composite preview | Photoshop user QC |
| Typography | raster backup vs native TySh, font available, glyph/readability | typography report/PSD | user QC Photoshop |
| PSD technical | size/mode/layer/group/mask/type/adjustment/readback | qa_report/bridge verify | machine check; Photoshop mở riêng |
| Final approval | toggle layers, visual quality, version/export | user status/version | chỉ người dùng đặt approved |

## Test theo subsystem

| Hệ thống | Tests hiện có | Acceptance đề xuất |
|---|---|---|
| Document/PSD | `tests/run_regression_tests.py`, `run_v1_2_tests.py` (chưa chạy lần này) | layer order, RGBA alpha, mask alignment, TySh, adjustment, group, dimensions, ag-psd readback và PS open. |
| MODE A | `run_grab_test.py`, `run_grab_economy_test.py`, regression scripts | sáng/tối, biên xe/tóc, occlusion, text overlay, low-res; missed/false pixels + residual BG. |
| MODE B | `run_v1_1_acceptance_tests.py`, `run_v1_2_tests.py` | variants valid, hierarchy/bounds, mandatory copy, brand, mobile readability. |
| MODE C | tests cần chọn theo module khi scope task retouch | mask integrity, non-destructive adjustment roundtrip, source unchanged, before/after. |
| MODE D | regression + existing Garena/Melbourne examples | từng object, background seam, 3D depth, text fallback, known flaws. |
| Project history | tests chọn theo `project_manager.py` changes | save/restore, autosave recovery, versioned refs integrity. |
| Privacy | `ai_providers.py`, local settings (static check only) | LOCAL_ONLY blocks external API/model fetch trong privacy test có scope. |

## Quy tắc không giả PASS

- `technical_checks_passed=true` chỉ áp dụng checks mà QA engine chạy.
- `PENDING_USER_PHOTOSHOP_REVIEW` giữ pending đến khi user mở/review; AI ghi findings nhưng không duyệt thay.
- Lỗi object/background/type trọng yếu là FAIL/WARNING độc lập, không lấy điểm trung bình che lỗi.
- Ghi project/version/input hash/model/config id/output; không ghi secret.

## Tiêu chí workflow người dùng (đề xuất)

1. Source được giữ nguyên; project lưu provenance.
2. Object yêu cầu có thể toggle/move; vùng không chắc/che khuất được cảnh báo.
3. Background không còn object/text cũ, không smear/repeat seam ở zoom mục tiêu, hoặc bị đánh dấu không đạt và giữ fallback.
4. Raster/source type và native editable type được phân biệt; nội dung không tự sửa.
5. Ghi rõ source resolution; resampling không gọi là AI super-resolution.
6. PSD mở trong Photoshop đúng dimensions/layers; user kiểm tra trực tiếp.
7. Machine QA và user approval là status riêng.

Đây là acceptance proposal cần fixture; không phải test result của lượt audit.
