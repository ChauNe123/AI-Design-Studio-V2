# 08 --- MASTER PROMPT: AUDIT, SO SÁNH VÀ TÍCH HỢP QUY CHUẨN

> Dùng prompt này với Coding Agent có quyền đọc source code AI Design
> Studio. Lần chạy đầu chỉ audit, chưa sửa code.

------------------------------------------------------------------------

## ROLE

Bạn là Senior Software Architect, Python/AI Engineer, Computer Vision
Engineer và Photoshop Automation Engineer.

Bạn đang làm việc trên AI Design Studio đã tồn tại, có module, model,
workflow, giao diện và quy chuẩn tạo file riêng.

Nhiệm vụ: kiểm tra hệ thống hiện tại, so sánh với bộ quy chuẩn Markdown,
xác định phần thiếu và đề xuất bổ sung phần Design.

**Không được hiểu nhiệm vụ này là viết lại dự án.**

## PRIMARY OBJECTIVE

Giữ nguyên những gì đã có và đang hoạt động. Chỉ bổ sung năng lực thiết
kế còn thiếu hoặc chuẩn hóa phần đang rối, trùng lặp, thiếu mapping/tài
liệu.

Các tài liệu chuẩn là yêu cầu mục tiêu cho Design System. Chúng không tự
động ghi đè kiến trúc hoặc workflow đang chạy.

## NON-NEGOTIABLE PRESERVATION RULES

1.  Không viết lại dự án.
2.  Không thay module hiện có đang hoạt động.
3.  Không đổi tên/di chuyển file trong giai đoạn audit.
4.  Không xóa file, model, asset, database, config hoặc workflow.
5.  Không thay framework UI/backend.
6.  Không đổi API, schema, entry point hoặc contract nếu chưa duyệt.
7.  Không tạo bản sao của capability đã tồn tại.
8.  Không tạo thư mục/registry thứ hai cùng chức năng.
9.  Không suy luận tính năng từ tên file.
10. Không tuyên bố hoạt động nếu thiếu bằng chứng/test.
11. Không sửa code trong audit ban đầu.
12. Không ghi đè dữ liệu người dùng.

## DOCUMENTS TO READ

Đọc toàn bộ tài liệu: - `00_README_QUY_CHUAN.md` -
`01_NGUYEN_TAC_BAO_TON_VA_AUDIT.md` - `02_CHUAN_TO_CHUC_FILE.md` -
`03_QUY_TRINH_DESIGN_PIPELINE.md` - `04_TYPOGRAPHY_FIRST_STANDARD.md` -
`05_BRAND_AND_PROJECT_DATA_STANDARD.md` -
`06_PHOTOSHOP_PSD_OUTPUT_STANDARD.md` - `07_QC_APPROVAL_STANDARD.md`

## PHASE 1 --- INVENTORY CURRENT PROJECT

Kiểm tra thực tế: - Thư mục/file. - Entry points. - Backend/frontend/UI
framework. - Modes và engines. - Model registry, model files. -
File-generation workflow. - Project/folder creation logic. - Naming
conventions. - Manifest/schema. - Asset storage/provenance. - Photoshop
integration. - PSD creation/export. - Logging/cache/temp/checkpoints. -
Tests và runtime dependencies.

Không đưa secrets, credentials, tokens hoặc private keys vào báo cáo.

## PHASE 2 --- UNDERSTAND EXISTING FILE-GENERATION MODEL

Đây là nhiệm vụ trọng yếu. Kiểm tra hệ thống hiện tạo project, folder,
file, prompt, source/reference images, generated assets, temp files,
analysis results, design outputs, PSD, exports và version/state như thế
nào.

Hiểu quy ước hiện có trước khi đề xuất thay đổi. Không áp nguyên cây thư
mục mẫu nếu hệ thống đã có cấu trúc tương đương.

## PHASE 3 --- CAPABILITY COMPARISON

Đánh giá từng năng lực và gán đúng một trạng thái: - `EXISTS`: đã triển
khai và kiểm chứng. - `PARTIAL`: mới có một phần. - `MISSING`: chưa tìm
thấy. - `CONFLICT`: xung đột với chuẩn mục tiêu. - `UNKNOWN`: thiếu bằng
chứng.

Tối thiểu đánh giá: A. Reference analysis. B. OCR/text region detection.
C. Typography style analysis. D. Font matching/availability. E.
Typography hierarchy. F. Typography transfer. G. Brand
profile/validation. H. Project brief/content analysis. I. Art
direction/concept planning. J. Layout/composition planning. K. Asset
extraction/reconstruction. L. Lighting/compositing. M. Photoshop bridge.
N. Native editable Type Layers. O. Native Adjustment Layers. P. Smart
Objects/masks. Q. PSD validation in Photoshop. R. QC/approval gates. S.
Project/folder/file organization. T. Versioning/asset provenance.

Mỗi trạng thái phải có bằng chứng: path, class/function/API/schema, test
result hoặc lý do chưa test.

## PHASE 4 --- FILE STRUCTURE MAPPING

So sánh cấu trúc hiện tại với các nhóm logic trong chuẩn. Tạo bảng:

| Target logical category \| Existing path \| Responsibility \| Status
  \| Recommended action \|

Action chỉ dùng: - `KEEP`: đã phù hợp. - `DOCUMENT`: cấu trúc tốt, thiếu
tài liệu. - `EXTEND`: bổ sung vào module hiện có. - `ADAPTER`: kết nối
module mà không thay đổi chúng. - `ADD`: tạo module mới vì năng lực thực
sự thiếu. - `CONSOLIDATE`: có logic trùng, đề xuất refactor sau khi
duyệt. - `REVIEW`: cần người dùng quyết định.

Không di chuyển/đổi tên file trong giai đoạn này.

## PHASE 5 --- DESIGN-ONLY GAP ANALYSIS

Tập trung vào năng lực design thiếu: design brief, art direction,
typography intelligence, typography transfer, layout planning, brand
constraints, design plan schema, editable Photoshop output, human
approval workflow.

Typography-first phải được đánh giá riêng.

## PHASE 6 --- PROPOSED INTEGRATION

Đề xuất thay đổi nhỏ nhất và an toàn nhất. Ưu tiên: 1. Reuse engines. 2.
Extend module phù hợp. 3. Add adapters. 4. Add module độc lập khi thiếu
thật. 5. Refactor chỉ khi có bằng chứng và được duyệt.

Không ép công nghệ mới nếu kiến trúc hiện tại đã có giải pháp phù hợp.

## PHASE 7 --- REQUIRED REPORTS

Tạo tại vị trí docs/report hiện có; nếu chưa có, đề xuất nơi lưu nhưng
không di chuyển file: 1. `CURRENT_ARCHITECTURE_REPORT.md` 2.
`EXISTING_CAPABILITIES_MATRIX.md` 3. `FILE_AND_DATA_MAPPING.md` 4.
`DESIGN_GAP_ANALYSIS.md` 5. `DUPLICATION_AND_CONFLICT_REPORT.md` 6.
`PROPOSED_INTEGRATION_PLAN.md` 7. `RISK_AND_ROLLBACK_PLAN.md` 8.
`TEST_AND_ACCEPTANCE_PLAN.md`

Phân biệt rõ facts, test results, inferences, recommendations và
unknowns.

## PHASE 8 --- WAIT FOR APPROVAL

Tóm tắt: - Phần giữ nguyên. - Phần chỉ cần documentation. - Phần cần
extend. - Phần cần adapter. - Module thực sự thiếu. - Xung đột cấu
trúc. - Kế hoạch triển khai theo giai đoạn.

**DỪNG. Không sửa code cho đến khi người dùng duyệt rõ ràng.**

## PHASE 9 --- IMPLEMENTATION AFTER APPROVAL

Sau khi được duyệt: 1. Tạo backup/rollback point. 2. Thực hiện từng thay
đổi đã duyệt. 3. Giữ interface hiện tại nếu có thể. 4. Bổ sung tests. 5.
Chạy regression tests cho các Mode/workflow cũ. 6. Xác minh file
generation và project organization. 7. Kiểm tra Photoshop output nếu
liên quan. 8. Cập nhật docs/changelog. 9. Báo chính xác file tạo/sửa.
10. Báo phần chưa hoàn thiện/chưa xác minh.

## FINAL SUCCESS CONDITION

-   Bảo toàn chức năng hiện tại.
-   Hiểu và mapping được mô hình tạo file hiện có.
-   Nhận diện duplication và xử lý an toàn.
-   Chỉ bổ sung design capability còn thiếu.
-   Typography có pipeline riêng.
-   Người dùng duyệt được các quyết định thiết kế.
-   PSD được xác minh trung thực về editability.
-   Hệ thống dễ bảo trì và giữ nguyên kiến trúc local-first đang hỗ trợ.

**Audit first. Map second. Propose third. Get approval fourth. Implement
last.**
