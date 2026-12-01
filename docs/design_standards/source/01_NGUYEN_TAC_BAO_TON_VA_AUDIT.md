# 01 --- NGUYÊN TẮC BẢO TỒN SOURCE VÀ AUDIT

## Mục tiêu

Đưa AI Design Studio về cấu trúc dễ hiểu, mở rộng và kiểm soát được mà
không phá vỡ những gì đã triển khai.

## Quy tắc không được vi phạm

1.  Không viết lại toàn bộ dự án.
2.  Không thay framework backend, frontend hoặc UI chỉ vì cấu trúc mẫu
    đề xuất công nghệ khác.
3.  Không đổi tên module hiện có nếu chưa chứng minh cần thiết.
4.  Không xóa file, model, asset, database, config hoặc workflow.
5.  Không di chuyển file trong giai đoạn audit.
6.  Không thay engine hiện tại bằng module mới có chức năng tương tự.
7.  Không sửa config quan trọng trước khi có backup và rollback.
8.  Không thay định dạng dữ liệu đang được module khác sử dụng.
9.  Không tự ý thay API, schema, hàm, đường dẫn hoặc contract hiện tại.
10. Không tuyên bố tính năng hoạt động nếu chưa đọc implementation hoặc
    kiểm thử.

## Kiểm kê bắt buộc

Kiểm tra: - Cấu trúc thư mục thực tế. - Entry points và cách chạy ứng
dụng. - Backend, frontend và UI framework. - Các Mode và engine hiện
có. - Module Python/JS và quan hệ import. - Model AI, weights,
tokenizer, config, runtime. - Database, schema và dữ liệu dự án. - Cấu
hình đường dẫn và biến môi trường. - Photoshop integration. - Cơ chế
tạo, lưu và xuất file. - Logging, cache, temp, checkpoint. - Test suite
và workflow người dùng.

## Bằng chứng

Mỗi kết luận phải có đường dẫn, class/function/API/schema, test liên
quan và kết quả chạy thử nếu có. Không suy luận tính năng chỉ từ tên
module.

## Bảng đối chiếu

  --------------------------------------------------------------------------------
  Năng lực       Thành phần     Trạng thái           Bằng chứng     Hành động
                 hiện tại                                           
  -------------- -------------- -------------------- -------------- --------------
  OCR text       Đường dẫn thực EXISTS/PARTIAL/...   Hàm/test       Giữ/bổ
  regions        tế                                                 sung/adapter

  Font matching  ...            ...                  ...            ...

  Reference      ...            ...                  ...            ...
  analysis                                                          
  --------------------------------------------------------------------------------

## Thứ tự ưu tiên tích hợp

1.  Dùng lại chức năng hiện có.
2.  Bổ sung vào module hiện có nếu ranh giới phù hợp.
3.  Tạo adapter kết nối hai thành phần.
4.  Tạo module mới độc lập khi thực sự thiếu.
5.  Chỉ refactor khi có lý do rõ ràng và được duyệt.

## Thay đổi an toàn

Trước thay đổi: liệt kê file, lý do, phụ thuộc, rủi ro, backup/rollback
và test. Sau thay đổi: chạy test liên quan, regression tests, kiểm tra
ứng dụng khởi động, workflow cũ và changelog.

## Báo cáo audit bắt buộc

-   `CURRENT_ARCHITECTURE_REPORT.md`
-   `EXISTING_CAPABILITIES_MATRIX.md`
-   `GAP_ANALYSIS.md`
-   `FILE_AND_DATA_MAPPING.md`
-   `INTEGRATION_PLAN.md`
-   `RISK_AND_ROLLBACK_PLAN.md`

Không sửa code cho đến khi người dùng duyệt kế hoạch.
