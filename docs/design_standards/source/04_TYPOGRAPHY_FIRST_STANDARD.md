# 04 --- TYPOGRAPHY-FIRST DESIGN STANDARD

## Mục tiêu

AI phải hiểu cách chữ hoạt động trong ảnh tham khảo và chuyển hóa nguyên
tắc đó sang nội dung mới. Không chỉ OCR; phải phân tích cấu trúc, phân
cấp, hình khối, nhịp điệu và quan hệ chữ-hình.

## Quy trình Typography Analysis

### A. Text Detection / OCR

Với từng text region, xác định nội dung, bounding box, baseline nếu có,
góc xoay, che khuất, OCR confidence, ngôn ngữ và hỗ trợ dấu tiếng Việt.
Không tự sửa OCR không chắc chắn mà không đánh dấu.

### B. Style Estimation

Ước lượng font category/family candidates, weight, width,
uppercase/lowercase, size tương đối, leading, tracking, alignment, màu,
contrast và effects. Phân biệt `detected`, `estimated`, `unknown`. Ảnh
raster không luôn đủ để xác định font gốc.

### C. Role Classification

Phân loại: primary headline, secondary headline, supporting question,
body copy, label/kicker, caption, CTA, brand signature, decorative text.

### D. Visual Hierarchy

Đánh giá prominence, kích thước, độ đậm, tương phản, vị trí, diện tích,
khoảng trống và quan hệ với hình ảnh. Chữ lớn nhất không nhất thiết là
điểm nhìn đầu tiên.

## Typography Transfer

1.  Giữ nguyên nguyên tắc hierarchy hữu ích.
2.  Giữ tinh thần font/weight nếu phù hợp brand.
3.  Tính lại line breaks theo nội dung mới.
4.  Tính lại text block width/height.
5.  Tính lại size và leading.
6.  Kiểm tra dấu tiếng Việt.
7.  Bố trí supporting copy theo thứ bậc.
8.  Kiểm tra ở kích thước hiển thị trên điện thoại.

Không bê nguyên vị trí/số dòng nếu nội dung mới khác độ dài. Không bóp
méo chữ. Không giảm font đến mức khó đọc để giữ layout cũ.

## Brand Typography

Brand guideline là nguồn chính thức. Nếu guideline quy định Poppins,
dùng font file và weight đã xác minh. Không tự thay font mà không báo.
Thiếu weight thì báo và đề xuất phương án.

## Typography QC

  Tiêu chí             Câu hỏi
  -------------------- -------------------------------------------
  Prominence           Headline có thu hút mắt đúng mức?
  Readability          Đọc được ở kích thước mobile?
  Hierarchy            Headline và supporting text có phân biệt?
  Brand fit            Font/weight có đúng guideline?
  Spacing              Leading/tracking hợp lý?
  Line breaks          Ngắt dòng tự nhiên, có chủ đích?
  Contrast             Chữ đủ tương phản?
  Vietnamese support   Dấu và glyph chính xác?

Điểm số nếu có chỉ là heuristic để so sánh phiên bản, không phải phép đo
khách quan tuyệt đối.

## Editable Typography Output

Ưu tiên Photoshop Type Layer thật. Lưu text, font, style/weight, size,
leading, tracking, color, position, alignment, text box dimensions và
transform. Nếu không tạo được Type Layer tương thích, báo rõ và đánh dấu
rasterized/fallback. Không giả mạo trạng thái editable.
