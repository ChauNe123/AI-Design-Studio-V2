# Quy chuẩn Design System — AI Design Studio V2

**Được tích hợp:** 2026-11-26 vào workspace chuẩn `D:\AI_Design_Studio_V2`. Lượt này chỉ thay đổi Markdown; không đổi code, API, schema, model, UI hoặc workflow.

## Nguồn và cách dùng

- `source/` giữ nguyên 9 tài liệu được cung cấp từ `D:\AI_DESIGN_STUDIO_MD_STANDARD`; bản gốc ngoài V2 không bị sửa.
- `reports/` chứa 8 báo cáo audit/mapping/gap/conflict/integration/risk/test.
- Quy chuẩn là **mục tiêu**; source code và artifact chứng minh **năng lực hiện hành**. Nếu lệch, báo `PARTIAL/CONFLICT/UNKNOWN`; không suy ra capability từ tên module.
- Bộ điều phối nhanh vẫn là root `AGENTS.md`, `PROJECT.md`, `DECISIONS.md`, `TASK_LOG.md`, `PROJECT_DOC_INDEX.md`.

## Đọc tiết kiệm token

1. Phiên mới: `AGENTS.md` + mục `Now / Blockers / Next` trong `PROJECT.md`.
2. Task design/PSD/QC: đọc README này, đúng 1 báo cáo liên quan và 1–2 file source trực tiếp liên quan.
3. Không đọc cả 9 chuẩn ở mọi task; chỉ mở file tương ứng (typography `source/04...`, project/brand `source/05...`, PSD `source/06...`, QC `source/07...`).
4. Chỉ dùng `source/08_MASTER_PROMPT...` cho đợt audit/tích hợp lớn.

## Báo cáo

- [Kiến trúc hiện tại](reports/CURRENT_ARCHITECTURE_REPORT.md)
- [Ma trận năng lực](reports/EXISTING_CAPABILITIES_MATRIX.md)
- [Mapping file/dữ liệu](reports/FILE_AND_DATA_MAPPING.md)
- [Khoảng trống Design](reports/DESIGN_GAP_ANALYSIS.md)
- [Trùng lặp và mâu thuẫn](reports/DUPLICATION_AND_CONFLICT_REPORT.md)
- [Kế hoạch tích hợp](reports/PROPOSED_INTEGRATION_PLAN.md)
- [Rủi ro/rollback](reports/RISK_AND_ROLLBACK_PLAN.md)
- [Test/nghiệm thu](reports/TEST_AND_ACCEPTANCE_PLAN.md)

## Phạm vi chốt

V2 là workspace local chính thức theo D-07. Audit trong lượt này là tĩnh; test chưa chạy. Không di chuyển, rename, xóa file lịch sử; không sửa source; không push GitHub. Các hạng mục code trong report là đề xuất cho task triển khai sau, không phải capability đã hoàn thành.
