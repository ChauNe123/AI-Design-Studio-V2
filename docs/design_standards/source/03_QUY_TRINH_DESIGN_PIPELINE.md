# 03 --- QUY TRÌNH DESIGN PIPELINE

## Mục tiêu

Chuyển ảnh tham khảo, nội dung và brand guideline thành thiết kế có chủ
đích, được duyệt theo giai đoạn và có thể triển khai trong Photoshop.

Pipeline là lớp điều phối bổ sung; phải gọi lại engine hiện có khi phù
hợp, không thay thế Mode A/B/C/D.

## Luồng tổng thể

``` text
USER INPUT
 -> PROJECT INITIALIZATION
 -> REFERENCE + BRAND + CONTENT ANALYSIS
 -> DESIGN BRIEF
 -> ART DIRECTION / CONCEPT
 -> LAYOUT + TYPOGRAPHY PLAN
 -> HUMAN APPROVAL
 -> ASSET PREPARATION
 -> COMPOSITION + LIGHTING
 -> PHOTOSHOP DOCUMENT BUILD
 -> TECHNICAL + VISUAL QC
 -> HUMAN APPROVAL
 -> FINAL EXPORT
```

## Giai đoạn 01 --- Project Initialization

-   Tạo project theo quy chuẩn hiện có.
-   Ghi nhận brand, nội dung, canvas, kênh xuất bản.
-   Lưu bản gốc input.
-   Tạo/cập nhật manifest.
-   Không tự suy đoán thông số chưa được cung cấp.

## Giai đoạn 02 --- Reference Analysis

Phân tích composition, typography, hierarchy, color, lighting, imagery,
graphic elements, negative space và communication style. Phân biệt điều
quan sát trực tiếp, ước lượng, suy luận và chưa xác định. Học nguyên tắc
thị giác, không sao chép máy móc thiết kế tham khảo.

## Giai đoạn 03 --- Brand Analysis

Đọc logo/variants, màu, font, clear space, minimum size, icon style,
visual motifs và do/don't. Không tự bịa thông số thiếu; đánh dấu
`UNKNOWN`.

## Giai đoạn 04 --- Content Analysis

Tách primary message, headline, supporting message, body copy,
proof/details, CTA, brand signature và caption-only content. Không mặc
định đưa toàn bộ caption lên artwork. Không thêm tính năng hoặc tuyên bố
không được cung cấp.

## Giai đoạn 05 --- Art Direction

Tạo brief gồm mục tiêu, đối tượng, thông điệp, mood, concept, visual
metaphor, composition, typography, color, asset và lighting direction.
Khi cần, đề xuất tối đa ba concept khác biệt thật sự. Không tự
production nếu người dùng yêu cầu duyệt concept.

## Giai đoạn 06 --- Layout và Typography Plan

Mỗi thành phần có: id, type, content/asset reference, x/y/width/height,
z_order, alignment, transform, priority, editable, brand constraint,
source/provenance. Typography bổ sung: font family, weight, size,
leading, tracking, line breaks, color, alignment, effects, text role và
confidence/verification status. Thông số phải được tính theo canvas và
font thực tế, không chọn tùy tiện rồi coi là đã xác minh.

## Giai đoạn 07 --- Asset Preparation

Dùng lại asset đã duyệt; dùng engine tách ảnh hiện có nếu phù hợp; giữ
ảnh gốc; ghi provenance; đánh dấu vùng AI tái tạo; kiểm tra độ phân
giải, mask edges và artifacts.

## Giai đoạn 08 --- Composition và Lighting

Dựng nền, foreground/midground/background; ghép chủ thể; khớp
perspective, scale, depth, sharpness; tạo shadow/reflection/lighting độc
lập; color grade; kiểm tra tương phản chữ. Không thêm hiệu ứng vô mục
đích.

## Giai đoạn 09 --- Photoshop Build

Chuyển design plan thành document/layers thực tế. Ưu tiên native
Photoshop objects và editable layers.

## Giai đoạn 10 --- QC và Export

Kiểm tra nội dung, brand, typography, layout, asset, ánh sáng, PSD, kích
thước và profile. Phân biệt tiêu chí tự động kiểm tra và tiêu chí cần
người duyệt.
