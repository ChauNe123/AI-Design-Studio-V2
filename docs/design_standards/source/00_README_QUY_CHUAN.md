# AI DESIGN STUDIO --- BỘ QUY CHUẨN TỔNG HỢP

## Mục đích

Chuẩn hóa quy trình tổ chức file, dữ liệu, pipeline thiết kế và prompt
điều phối cho AI Design Studio hiện có.

## Nguyên tắc cốt lõi

**Đây là bộ quy chuẩn bổ sung và hợp nhất, không phải yêu cầu viết lại
dự án.**

-   Giữ nguyên thư mục, module, model, giao diện, workflow và chức năng
    hiện có nếu chúng đang hoạt động.
-   Không đổi tên, di chuyển, xóa hoặc ghi đè thành phần hiện có chỉ để
    khớp cấu trúc mẫu.
-   Kiểm kê và lập bản đồ cấu trúc hiện tại trước.
-   Chỉ bổ sung phần thực sự thiếu; ưu tiên adapter, registry, manifest
    hoặc module mới độc lập.
-   Nếu chuẩn mới xung đột với cách tổ chức hiện tại, báo cáo và đề xuất
    mapping; không tự ý di chuyển dữ liệu.
-   Mọi thay đổi phải có backup/rollback và kiểm thử hồi quy.

## Danh sách tài liệu

  ---------------------------------------------------------------------------------
  File                                          Vai trò
  --------------------------------------------- -----------------------------------
  `01_NGUYEN_TAC_BAO_TON_VA_AUDIT.md`           Kiểm kê và bảo toàn source

  `02_CHUAN_TO_CHUC_FILE.md`                    Mô hình thư mục logic và mapping

  `03_QUY_TRINH_DESIGN_PIPELINE.md`             Quy trình từ input đến PSD/QC

  `04_TYPOGRAPHY_FIRST_STANDARD.md`             Phân tích và triển khai typography

  `05_BRAND_AND_PROJECT_DATA_STANDARD.md`       Brand profile và project input

  `06_PHOTOSHOP_PSD_OUTPUT_STANDARD.md`         PSD, layer và xác minh editability

  `07_QC_APPROVAL_STANDARD.md`                  QC, approval gates và báo cáo

  `08_MASTER_PROMPT_AUDIT_AND_INTEGRATION.md`   Prompt Coding Agent kiểm tra và
                                                tích hợp
  ---------------------------------------------------------------------------------

## Cách sử dụng

1.  Sao lưu source hiện tại.
2.  Đưa bộ tài liệu vào thư mục docs riêng hoặc cung cấp trực tiếp cho
    Coding Agent.
3.  Chạy prompt trong `08_MASTER_PROMPT_AUDIT_AND_INTEGRATION.md`.
4.  Chỉ yêu cầu audit và mapping ở lần chạy đầu; chưa sửa code.
5.  Đọc báo cáo đối chiếu: đã có, còn thiếu, cần adapter, xung đột.
6.  Duyệt kế hoạch tích hợp.
7.  Triển khai từng phần nhỏ và chạy regression tests.

## Phạm vi

Bộ quy chuẩn tập trung vào phần Design System: phân tích ảnh tham khảo,
typography, art direction, layout, asset, compositing, Photoshop bridge,
PSD và QC.

Các Mode A/B/C/D và chức năng hiện tại là tài sản cần bảo toàn, không
mặc định phải thay thế.

## Trạng thái kiểm kê

-   `EXISTS`: đã có và đã kiểm chứng.
-   `PARTIAL`: có một phần nhưng chưa đủ.
-   `MISSING`: chưa có.
-   `CONFLICT`: có nhưng xung đột với chuẩn/kiến trúc.
-   `UNKNOWN`: chưa đủ bằng chứng.

Không đánh dấu `EXISTS` chỉ dựa vào tên file hoặc tên class. Phải đọc
code và/hoặc chạy test.
