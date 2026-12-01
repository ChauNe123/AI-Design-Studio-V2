# Rủi ro và rollback

## Thay đổi tài liệu đợt 2026-11-26

- 9 standards source được sao chép byte-for-byte vào `docs/design_standards/source/`; bản gốc ngoài V2 không đổi.
- Tạo `docs/design_standards/README.md` + 8 reports và `INSTALL.md`; cập nhật `AGENTS.md`, `PROJECT.md`, `DECISIONS.md`, `TASK_LOG.md`, `PROJECT_DOC_INDEX.md`, `README.md`.
- Không chạm `core/`, `ui/`, models, project artifacts, API; không chạy test, commit hoặc push.
- Trước sửa, root Markdown được backup tại task scratch `C:\Users\BUM\Documents\Codex\2026-11-25\new-chat\work\v2_md_standard_rollback_20261126\`.

## Rủi ro

| Rủi ro | Mức | Giảm thiểu |
|---|---|---|
| Bản V2 standards lệch nguồn ngoài | Medium | Ghi source/date; hash verify; khi source đổi thì cập nhật có version. |
| Audit lỗi thời khi code đổi | High | Snapshot date/static scope; sửa code thì update report liên quan. |
| Chuẩn bị hiểu thành feature hiện hữu | High | Ma trận có statuses/evidence; không nâng `PARTIAL` nếu chưa chứng minh. |
| Refactor làm hỏng workflow | High | Preserve source, map trước; adapter/extend ưu tiên rename/move sau. |
| Local vs GitHub lệch | Medium | D-07 local-first, sync chỉ theo yêu cầu. |
| Setup thiếu weights/path máy khác | Medium | Install guide nói rõ script không verify mọi weights; config PS phụ thuộc máy. |
| Loopback bị hiểu là public server | Low | Ghi rõ `127.0.0.1`; không thay binding. |

## Rollback

- File trung tâm: khôi phục từng file từ task scratch backup, không ghi đè file ngoài allowlist.
- File mới: nếu yêu cầu rollback, chỉ bỏ `docs/design_standards/` và `INSTALL.md` do đợt này tạo; giữ nguyên docs lịch sử.
- Không có rollback code vì không sửa code. Không tạo commit/push.
