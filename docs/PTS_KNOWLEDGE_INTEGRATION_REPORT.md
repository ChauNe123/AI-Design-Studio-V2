# BÁO CÁO TÍCH HỢP KHO TRI THỨC PHOTOSHOP & NÂNG CẤP ENGINE (`AI_Design_Studio_V2`)

> **Ngày hoàn tất:** `2026-12-01`
> **Workspace:** `D:\AI_Design_Studio_V2` (`v1.6.0`, Schema `DesignDocument v1.2.0`)
> **Nguồn tri thức (READ-ONLY):** `D:\PTS_Knowledge_Pack` → `D:\AI_Design_Studio_V2\knowledge\`

---

## 1. PHA 1 — NẠP TRI THỨC & KÍCH HOẠT TẦNG AGENT

### 1.1. Dữ liệu đã copy nguyên vẹn (READ-ONLY) vào `knowledge/`
- `knowledge/courses/qua_hd_pts/` (`INDEX.md`, `PSD_ANATOMY.md`, `SUPPLEMENTS_AND_ASSETS.md`, `VISUAL_CHEATSHEETS.md`, `lessons/` gồm các chương 1–7 + bài bonus).
- `knowledge/INSTALL_AT_WORK.md`.
- `knowledge/skills/` (đủ 6 file READ-ONLY gốc):
  1. `knowledge/skills/SKILLS_INDEX.md` (`3,917 bytes`)
  2. `knowledge/skills/skill_01_selection_masking.md` (`7,527 bytes`)
  3. `knowledge/skills/skill_02_blending_lighting.md` (`8,458 bytes`)
  4. `knowledge/skills/skill_03_filters_effects.md` (`7,621 bytes`)
  5. `knowledge/skills/skill_04_retouch_non_destructive.md` (`8,023 bytes`)
  6. `knowledge/skills/skill_05_color_grading_psd_structure.md` (`8,259 bytes`)

### 1.2. Cập nhật tầng hướng dẫn & pipeline
- **`AGENTS.md` (dòng 71–76):** Thêm mục `## 6. BỘ SKILL PHOTOSHOP CHUẨN (BẮT BUỘC TRA CỨU)`, yêu cầu mọi phiên làm việc khi sửa xử lý ảnh hoặc `core/` phải đọc `knowledge/skills/SKILLS_INDEX.md` và `skill_01..05_*.md` trước, đồng thời khóa READ-ONLY `knowledge/courses/` và `knowledge/skills/`.
- **`.gitignore` (dòng 19–25):** Chặn tracking video/archive nặng (`*.mp4`, `*.mov`, `*.avi`, `*.zip`, `*.rar`, `*.7z`) trong `knowledge/`.
- **`core/design_pipeline.py` (dòng 11, 50):** Thêm hằng `PTS_SKILLS_INDEX = "knowledge/skills/SKILLS_INDEX.md"` và ghi `"skills_index"` vào `init_project_manifest()`.

---

## 2. PHA 2 — BẢN ĐỒ ÁNH XẠ `SKILL` → `CORE/` & PSD EXPORTER

| Skill tham chiếu | File & Hàm nâng cấp | Nội dung kỹ thuật đã triển khai (100% CPU/RAM Offline) |
| :--- | :--- | :--- |
| **Skill 01** (`Selection & Masking`) | `core/segmentation_engine.py`<br>`export_non_destructive_masked_layer()` | Xuất layer không phá hủy: giữ RGB gốc (có tùy chọn khử viền màu nền tại dải bán trong suốt) và tách riêng Layer Mask grayscale cắt khớp `(x, y, width, height)` cho `ag-psd` (`layer.mask`), đồng thời giữ toàn bộ bản vá `_remove_small_specks`, `enforce_solid_core_alpha` và 1px choke. |
| **Skill 02** (`Blending & Lighting`) | `core/effects_engine.py`<br>`blend_layers()`, `create_contact_and_cast_shadow()`, `apply_light_wrap()` | Triển khai công thức `float32` cho `multiply`, `screen`, `overlay`, `soft light`, `color dodge`, `linear dodge`, `linear light`, `darken`, `lighten`, `color`, `luminosity`; tách riêng 2 lớp bóng `Contact_Shadow` + `Cast_Shadow` (`Multiply`) và hiệu ứng bám sáng môi trường (`Light Wrap`). |
| **Skill 03** (`Filters & Layer Styles`) | `core/effects_engine.py`<br>`apply_high_pass_sharpen()`, `apply_film_grain()`, `build_psd_lmfx()` | High Pass + `Overlay`, Film Grain nền xám 50% + `Soft Light`, và hàm tạo cấu trúc `psd_effects` (`lmfx`: `drop_shadow`, `stroke`, `outer_glow`, `inner_shadow`) đồng bộ `global_angle` cho `ag-psd`. |
| **Skill 04 & 05** (`Retouch FS`, `Color Grading`, `PSD Tree`) | `core/retouch_analyzer.py`<br>`compute_frequency_separation()`, `evaluate_adjustment_stack()`, `run_non_destructive_studio_retouch_pipeline()` | Tách tần số chuẩn Photoshop (`LF = GaussianBlur`, `HF = (Orig - LF)/2 + 128` chế độ `linear light`); nâng cấp `evaluate_adjustment_stack()` hỗ trợ `mask_file`, `blend_mode` và `clipping` trên cả layer raster; bổ sung pipeline Non-Destructive V2 gồm nền sạch `LaMa ONNX` + `Contact/Cast Shadow` (`Multiply`) + `03_Product_Original_Pixels` (Layer Mask) + `Frequency Separation` (`clipping=True`) + `Intrinsic Lighting` (`Screen`/`Soft Light`/`Multiply`, `clipping=True`) + Live Adjustment Layers (`Curves`, `Vibrance`, `Color Balance`, `clipping=True`). |
| **Schema & PSD Bridge** | `core/design_document.py` (`VALID_BLEND_MODES`), `core/psd_bridge.js` (`normalizeBlendMode`), `core/server.py` (`/api/retouch`) | Hỗ trợ hợp lệ `"linear light"` và `"linear dodge"`; mở tùy chọn `non_destructive_v2` (mặc định `False`, tương thích ngược 100%). |
| **QA Non-Destructive** | `core/qa_engine.py`<br>`check_non_destructive_structure()`, `export_and_qa_all()` | Kiểm tra tính hợp lệ `blend_mode`, tồn tại `mask_file`, tính đúng đắn của chuỗi `clipping` trong từng Group và thống kê `masked_layers`, `clipped_layers`, `live_adjustments`, `frequency_separation_layers` trong `qa_report.json`, giữ nguyên `visual_qc_status = "PENDING_USER_PHOTOSHOP_REVIEW"`. |

---

## 3. PHA 3 — KIỂM THỬ HỒI QUY & XUẤT LẠI PSD THỰC TẾ

### 3.1. Kết quả `python tests/run_regression_tests.py`
- **Tổng kết:** **ALL PASSED (13/13)** (`exit code 0`):
  - 11/11 test cũ (`MODE_A` x7, `MODE_B` x2, `RETOUCH::test_18_layer_product_retouch_psd`, `API::system_redesign_save_export`) đều `PASS`.
  - `KNOWLEDGE::pts_skills_pack_verified`: `PASS` (đủ 6 file `knowledge/skills/` + `INDEX.md`, `PSD_ANATOMY.md`).
  - `RETOUCH::test_non_destructive_v2_psd`: `PASS` (`12 layers`, `726,733 bytes`, đọc lại qua `ag-psd` xác nhận `masked_layer_count >= 1`, `clipped_layer_count >= 5`, `adjustment_layer_count >= 3`, có đủ `linear light`, `multiply`, `screen`, `soft light`, `non_destructive_check.ok == true`).

### 3.2. Kết quả xuất lại `projects/oneway_taxi_fb_1080x1350/oneway_taxi_fb_1080x1350_studio.psd`
- **File xuất:** `D:\AI_Design_Studio_V2\projects\oneway_taxi_fb_1080x1350\oneway_taxi_fb_1080x1350_studio.psd` (`11,449,662 bytes`, `1080×1350`, `6 groups`, `14 layers`).
- **`technical_checks_passed`:** `true` (`qa1`, `qa2`, `qa3`, `schema_valid` đều `true`; `non_destructive_check.ok = true`, `masked_layers = 11`).
- **`strict_quality_passed`:** `false` (`strict_quality_issues` ghi nhận 6 mục: `02a_Decor_TopRight_Pin` 1 stray speck & `bg_fringe_pct=28.15%`, `02b_Decor_Left_Emoji` `bg_fringe_pct=19.71%`, `03_Road_3D_Amodal` 12 stray specks, `05_Hand_Smartphone` `edge_halo_pct=6.73%`, `Composite MAE vs source = 55.32`).
- **`visual_qc_status` (D-05):** `PENDING_USER_PHOTOSHOP_REVIEW` — chờ người dùng mở trực tiếp trong Adobe Photoshop để duyệt thị giác.
