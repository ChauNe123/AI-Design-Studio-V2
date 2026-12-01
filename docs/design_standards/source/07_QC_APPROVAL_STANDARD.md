# 07 --- QC, APPROVAL GATES VÀ BÁO CÁO

## Mục tiêu

Tách kiểm tra tự động khỏi quyết định thẩm mỹ. AI hỗ trợ QC; người dùng
giữ quyền duyệt cuối.

## Approval gates

  Gate   Nội dung              Điều kiện đi tiếp
  ------ --------------------- ----------------------------------
  G01    Reference analysis    Người dùng xác nhận phân tích
  G02    Brand/content brief   Brand và nội dung đúng
  G03    Art direction         Concept được duyệt
  G04    Layout/typography     Hierarchy và bố cục được duyệt
  G05    Assets/composition    Hình ảnh và ghép hình được duyệt
  G06    Lighting/color        Ánh sáng và màu được duyệt
  G07    PSD/QC                File và cấu trúc được kiểm tra
  G08    Final export          Người dùng duyệt bản cuối

Có thể bỏ gate không cần thiết theo loại tác vụ nhưng phải ghi lý do.
Không giả lập approval.

## QC categories

-   **Brand:** logo, màu, font, do/don't.
-   **Content:** chính tả, đủ ý, không thêm claim, dấu tiếng Việt.
-   **Typography:** prominence, readability, hierarchy, consistency,
    spacing, line breaks, contrast.
-   **Composition:** focal point, balance, alignment, negative space,
    safe margins, mobile readability.
-   **Image:** mask edges, perspective, scale, depth, lighting,
    shadow/reflection, artifacts.
-   **Technical:** canvas, color mode/profile, PSD mở được, layer
    integrity, editable text, native adjustment, export dimensions.

## Trạng thái

-   `PASS`: đã kiểm tra và đạt.
-   `FAIL`: đã kiểm tra và không đạt.
-   `WARNING`: có rủi ro.
-   `NOT_TESTED`: chưa kiểm tra.
-   `NOT_APPLICABLE`: không áp dụng.

Không dùng điểm trung bình để che lỗi nghiêm trọng.

## Severity

-   `BLOCKER`: không thể bàn giao.
-   `MAJOR`: sai brand, typography hoặc bố cục trọng yếu.
-   `MINOR`: lỗi nhỏ.
-   `INFO`: cảnh báo/đề xuất.

## QC report

Ghi project/version, thời gian, file kiểm tra, môi trường, tiêu chí,
trạng thái, bằng chứng, lỗi, severity, đề xuất sửa và mục cần human
review.

## Không tự duyệt

AI chỉ được đề xuất `READY_FOR_HUMAN_REVIEW`, không tự chuyển thành
`USER_APPROVED`. Chỉ người dùng có quyền xác nhận phê duyệt cuối.
