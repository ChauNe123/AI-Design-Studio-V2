# 02 --- CHUẨN TỔ CHỨC FILE VÀ DỮ LIỆU

## Nguyên tắc

Đây là mô hình logic đích, không phải lệnh di chuyển source. Ánh xạ thư
mục hiện tại vào các nhóm chức năng. Nếu cấu trúc hiện tại đã tốt, giữ
nguyên và chỉ cập nhật tài liệu/mapping.

## Nhóm logic

  Nhóm               Nội dung
  ------------------ ---------------------------------------------------
  SYSTEM             Cấu hình, log, cache, checkpoint, registry
  CORE               Các engine xử lý hiện có
  MODELS             Model weights, config, tokenizer, runtime
  KNOWLEDGE          Kiến thức thiết kế và tài liệu nguồn
  BRAND_PROFILES     Brand guideline và brand tokens
  PROJECTS           Input, phân tích, thiết kế, output theo dự án
  ASSET_LIBRARY      Ảnh, icon, texture, font có quyền sử dụng, mockup
  PHOTOSHOP_BRIDGE   Plugin, script, adapter Photoshop
  PROMPTS            System, project và task prompts
  QC_REPORTS         Báo cáo kiểm tra
  EXPORTS            Bản xuất cuối

## Cấu trúc logic tham khảo

``` text
AI_DESIGN_STUDIO/
├── system/
├── core/
│   ├── existing_modes/
│   └── design_system/
├── models/
├── knowledge_base/
├── brand_profiles/
├── projects/
├── asset_library/
├── photoshop_bridge/
├── prompts/
├── qc_reports/
└── exports/
```

Tên thực tế có thể khác. Không đổi tên chỉ để giống ví dụ.

## Cấu trúc project chuẩn

``` text
PROJECT_NAME/
├── 01_INPUT/
│   ├── references/
│   ├── brand_guideline/
│   ├── content/
│   └── user_instructions/
├── 02_ANALYSIS/
├── 03_ART_DIRECTION/
├── 04_ASSETS/
│   ├── original/
│   ├── extracted/
│   ├── generated/
│   └── approved/
├── 05_COMPOSITION/
├── 06_TYPOGRAPHY/
├── 07_PSD/
├── 08_PREVIEW/
├── 09_QC/
└── 10_FINAL/
```

Nếu project hiện tại dùng cấu trúc khác, tạo mapping/manifest thay vì di
chuyển dữ liệu.

## Quy tắc đặt tên

Dùng tên rõ nghĩa, tránh `new`, `final2`, `test_latest`. - Project:
`BRAND_CAMPAIGN_TOPIC_YYYYMM` - Working file: `PROJECT_STAGE_v001` -
Preview: `PROJECT_PREVIEW_v001` - PSD: `PROJECT_EDITABLE_v001` - QC:
`PROJECT_QC_v001`

Không ghi đè bản gốc; tăng version khi lưu thay đổi.

## Nguồn gốc asset

Phân biệt: - `original`: người dùng cung cấp, không sửa. - `extracted`:
tách từ ảnh nguồn. - `generated`: AI tạo mới. - `reconstructed`: AI phục
hồi/vẽ bù. - `approved`: đã được người dùng duyệt. - `exported`: bản
xuất bàn giao.

Lưu metadata phù hợp: source path, created_by, created_at, project_id,
version, approval_status, license/source.

## Manifest

Dùng JSON/YAML theo chuẩn hiện có, không tạo định dạng mới nếu đã có
manifest tương đương. Các trường logic: project_id, brand_id, canvas,
input_assets, reference_assets, content_version, design_plan_version,
current_stage, approval_status, output_paths, timestamps.

## Chống trùng lặp

Kiểm tra thư mục/registry hiện tại trước khi tạo mới. Nếu đã có cấu trúc
tương đương, dùng lại hoặc lập mapping. Không tạo song song các thư
mục/registry cùng chức năng.
