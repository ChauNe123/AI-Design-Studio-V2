# 06 --- PHOTOSHOP VÀ PSD OUTPUT STANDARD

## Mục tiêu

PSD phải có cấu trúc hợp lý và khả năng chỉnh sửa thực tế. Không đồng
nhất file có đuôi `.psd` với document Photoshop chuyên nghiệp.

## Thành phần ưu tiên

-   Layer Groups có tên rõ ràng.
-   Editable Type Layers.
-   Smart Objects cho asset cần bảo toàn nguồn.
-   Layer Masks.
-   Native Adjustment Layers khi workflow hỗ trợ.
-   Native Layer Styles khi workflow hỗ trợ.
-   Layer ảnh riêng.
-   Lighting/effects độc lập khi có thể.
-   Original source được bảo toàn.

## Ví dụ nhóm layer

``` text
00_GUIDES
01_BACKGROUND
02_ENVIRONMENT
03_MAIN_SUBJECT
04_SECONDARY_OBJECTS
05_SHADOWS_AND_REFLECTIONS
06_LIGHTING
07_GRAPHIC_ELEMENTS
08_TYPOGRAPHY
09_BRAND_IDENTITY
10_COLOR_GRADING
11_QC_NOTES
```

Đây là cấu trúc gợi ý; điều chỉnh theo loại thiết kế và quy ước hiện có.

## Tính trung thực của layer

Không đặt tên `Curves` cho pixel layer đã chỉnh màu; không gọi chữ
rasterized là editable text; không gọi layer là Smart Object hoặc mask
nếu thực tế không phải; không tuyên bố PSD đã kiểm chứng nếu chưa mở
trong Photoshop.

## Photoshop integration

Ưu tiên cơ chế đang hoạt động. Nếu bổ sung, kiểm tra API và phiên bản
Photoshop; đánh giá UXP/DOM/API và JSX/ExtendScript theo khả năng thực
tế; tách Photoshop bridge khỏi AI inference; dùng adapter thay vì buộc
mọi engine phụ thuộc trực tiếp vào Photoshop. Không giả định mọi native
layer type đều tạo được qua mọi API/thư viện.

## PSD validation

1.  Kiểm tra file tồn tại và kích thước.
2.  Mở bằng Photoshop thực tế.
3.  Kiểm tra dimensions và color profile.
4.  Kiểm tra groups/order.
5.  Kiểm tra text/font.
6.  Kiểm tra Smart Objects.
7.  Kiểm tra masks.
8.  Kiểm tra Adjustment Layer type.
9.  Kiểm tra layer styles.
10. Lưu/mở lại nếu cần.

Báo rõ lỗi và fallback nếu thành phần không tạo được native.

## Output package

-   Editable PSD.
-   Preview PNG.
-   Export PNG/JPG theo yêu cầu.
-   Design plan.
-   Typography report.
-   Layer structure report.
-   QC report.
-   Asset provenance.
-   Font/model warnings.

Không tạo file rỗng/placeholder rồi báo hoàn thành.
