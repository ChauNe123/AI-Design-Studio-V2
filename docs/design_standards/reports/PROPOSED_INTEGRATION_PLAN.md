# Kế hoạch tích hợp quy chuẩn vào V2

## Trạng thái

**Đã làm:** sao chép 9 chuẩn nguyên trạng; tạo README, 8 báo cáo audit; thêm INSTALL; cập nhật bộ điều phối và D-07. **Không sửa source/API/schema/UI/model; test chưa chạy; không push.** Các việc dưới đây ghi PROPOSED là đề xuất, không phải implementation.

## Pha 0 — Docs (DONE)

Tổ chức standards tại `docs/design_standards/source/`, reports tại `reports/`; ghi canonical workspace; README chỉ ra cách đọc tiết kiệm token; index/status/log cập nhật.

## Pha 1 — Chốt acceptance contract (PROPOSED)

- Chốt input/output của user workflow JPG/PNG local → PSD → user Photoshop QC.
- Chốt image quality warning, requested objects, occlusion, original fallback, background acceptance, raster/native type, layer naming.
- Tách `technical_status`, `visual_qc_status`, `user_approval_status`; D-05 vẫn cho phép xuất PSD trước user QC nhưng AI không tự duyệt.
- Lập fixture list và checklist thủ công trước khi đổi thuật toán.

## Pha 2 — Đo capability bằng fixture (PROPOSED)

Chọn mẫu đại diện A/B/C/D hiện có; chạy theo từng mode; lưu version mới, không ghi đè. Đo mask contamination/missed object, inpaint seams, text confidence, PSD structure. Phân biệt test result với Photoshop review.

## Pha 3 — Thiết kế thay đổi tối thiểu (PROPOSED)

Nếu thiếu data contract, extend DesignDocument tương thích hoặc adapter; không tạo schema song song. Reuse `brand`/assets trước khi tạo brand registry. Approval state backward-compatible. Khảo sát Smart Object support trước khi hứa capability.

## Pha 4 — Implement có scope (PROPOSED)

Ưu tiên P0 QC/segmentation/background safety → P1 brief/type/layout → P2 provenance/Smart Object/version. Mỗi task: allowlist file, rollback, test mục tiêu + regression, so sánh artifact; local trước, GitHub chỉ theo yêu cầu.

## Pha 5 — Nghiệm thu

Auto QA → agent visual findings → Photoshop user review/approval là ba kết quả riêng. Không tự chuyển `PENDING_USER_PHOTOSHOP_REVIEW` thành approved.
