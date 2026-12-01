# 00 — Executive Summary

**Ngày:** 2026-11-27  
**Phạm vi:** Read-only audit theo MASTER PROMPT; đọc source, UI, config, model presence, tài liệu và Git status. Không sửa source, không cài package/model, không đổi config, không push.  
**Runtime:** Python tests `NOT_TESTED`: `python`/`py` resolve tới WindowsApps alias và không chạy được trong phiên này. Node/npm có sẵn; chỉ kiểm tra sự hiện diện dependencies/model, chưa chạy inference.

## Kết luận

V2 có nền tảng ứng dụng local-first thực: Mode A/B/C và banner route Mode D được nối UI→API→engine; `DesignDocument` v1.2.0 là contract đầu ra; có editor, project/version/autosave, PSD writer và technical QA.

Khoảng cách lớn nhất với mục tiêu AI thiết kế đầu-cuối là orchestration. `design_pipeline.py`, `brand_profile.py`, `qc_approval.py` có helper nhưng chưa được gọi từ server/UI như workflow. Generate nhận form rồi chạy engine+QA+export trong một request. Chưa thấy persistent approval gates hoặc repair loop.

Chất lượng chưa ổn định vì ảnh flatten làm mơ hồ ranh giới object/chữ; OCR và font matching chỉ là ước lượng; inpainting không thể biết nội dung thật bị che; decomposer còn đặc thù mẫu; QA đo cấu trúc và một số heuristic chứ chưa đủ để chấm thiết kế. Project docs ghi nhận output còn lỗi mask/object/background/OCR và visual review pending hoặc chưa đạt.

## Điểm mạnh

- Call chain thực tế UI→API→Mode A/B/C/banner/Generate→DesignDocument→QA→PSD.
- Có local model files cho RMBG, SlimSAM, DETR, LaMa, OCR data và font Việt; `LOCAL_ONLY` có guard chặn remote model/OCR.
- Có editor, segment/reconstruct, layer/group, autosave/version/restore.
- QA engine tách technical checks và `PENDING_USER_PHOTOSHOP_REVIEW`.

## Rủi ro chính

1. Python runtime không khả dụng nên regression chưa tái xác minh.
2. Plan/approval helper chưa điều phối flow; chưa có cổng duyệt xuyên suốt UI.
3. `poster_decomposer.py` chưa có route riêng được xác nhận; decomposer không tổng quát.
4. Knowledge truy xuất JSON; chưa thấy Markdown discover/parse/index/retrieve/inject/trace.
5. ag-psd read-back không phải Photoshop GUI acceptance; không thấy Smart Object serialization.
6. UI/route/schema version strings chưa đồng nhất.

## Thứ tự đề xuất

Không viết lại engine. Ưu tiên: (P0) acceptance/status contract và Python test reproducibility; (P1) nối plan đã duyệt vào engine adapters; (P1) typography/reference confidence; (P2) Markdown retrieval có provenance và QC repair có kiểm soát; (P3) PSD/offline health. Chi tiết ở `09_IMPLEMENTATION_ROADMAP.md`.

**Dừng tại Phase 5:** báo cáo/đề xuất đã hoàn tất; không thay đổi source.
