# Hướng dẫn Cài đặt Bộ Tri thức vào `AI_Design_Studio_V2` (1 Phút)

Tài liệu này dùng để đưa toàn bộ bộ Skill Photoshop offline (`PTS_Knowledge_Pack`) sang máy công ty và cấu hình cho AI Coding Agent tự động tuân thủ khi viết code xử lý ảnh (`Python/OpenCV/Pillow` + `ag-psd`).

---

## Bước 1: Giải nén vào dự án trên máy công ty (30 giây)

1. Copy file `PTS_Knowledge_Pack.zip` lên máy công ty.
2. Giải nén vào thư mục gốc của dự án `AI_Design_Studio_V2` sao cho cấu trúc trông như sau:

```text
AI_Design_Studio_V2/
├── AGENTS.md
└── PTS_Knowledge_Pack/
    ├── INSTALL_AT_WORK.md
    ├── skills/
    │   ├── SKILLS_INDEX.md
    │   ├── skill_01_selection_masking.md
    │   ├── skill_02_blending_lighting.md
    │   ├── skill_03_filters_effects.md
    │   ├── skill_04_retouch_non_destructive.md
    │   └── skill_05_color_grading_psd_structure.md
    └── courses/
        └── qua_hd_pts/
            ├── INDEX.md
            ├── PSD_ANATOMY.md
            ├── SUPPLEMENTS_AND_ASSETS.md
            ├── VISUAL_CHEATSHEETS.md
            └── lessons/ (59 bài chi tiết theo mốc [mm:ss])
```

*(Lưu ý: Toàn bộ tài liệu Skill đều thuần Markdown, chạy **100% offline trên CPU/RAM**, không cần GPU hay API bên ngoài).*

---

## Bước 2: Dán đoạn quy tắc vào `AGENTS.md` (30 giây)

Mở file `AGENTS.md` (hoặc tạo mới tại thư mục gốc `AI_Design_Studio_V2/AGENTS.md`) và dán nguyên khối bên dưới vào:

```markdown
## Photoshop & Image Pipeline Knowledge (`PTS_Knowledge_Pack`)

Khi phát triển hoặc sửa bất kỳ tính năng xử lý ảnh (`OpenCV`, `NumPy`, `Pillow`), tách nền, hòa trộn ánh sáng, retouch hoặc xuất cấu trúc `.psd` (`ag-psd`) trong `AI_Design_Studio_V2`:

1. **Bắt buộc tra cứu trước khi viết code**: Mở `PTS_Knowledge_Pack/skills/SKILLS_INDEX.md` để xác định và đọc toàn bộ các file `skill_01..05` liên quan đến tác vụ hiện tại.
2. **Tuân thủ thông số & kiến trúc chuẩn**:
   - Giữ quy trình **Non-Destructive** (tách riêng `layer.imageData`, `layer.mask`, `clipping: true`, `layer.adjustment`, `layer.effects`).
   - Áp dụng đúng công thức `float32` cho Blend Mode, khử halo RGB trước khi ghép nền, tạo đủ **2 tầng bóng** (Contact Shadow + Cast Shadow) khi ghép vật thể, và bảo vệ skin tone bằng `Luminosity` Curves / `Vibrance`.
   - Khi cần kiểm chứng tham số gốc từ khóa học hoặc cấu trúc PSD mẫu, tra thêm tại `PTS_Knowledge_Pack/courses/qua_hd_pts/INDEX.md`, `PSD_ANATOMY.md` và `VISUAL_CHEATSHEETS.md`.
3. **Bắt buộc chạy Checklist QC**: Kiểm tra đủ toàn bộ mục QC ở cuối mỗi file Skill trước khi bàn giao kết quả hoặc chốt pipeline.
```

---

## Bước 3: Xác nhận nhanh với Agent tại công ty

Mở chat với Agent trong dự án `AI_Design_Studio_V2` và nhắn:
> *"Hãy đọc `AGENTS.md` và `PTS_Knowledge_Pack/skills/SKILLS_INDEX.md`, tóm tắt lại các quy tắc tách nền, bóng đổ và xuất PSD chuẩn bạn sẽ áp dụng cho dự án."*
