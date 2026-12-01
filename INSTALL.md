# Cài đặt và chạy AI Design Studio V2 (Windows)

## Yêu cầu theo source hiện tại

- Windows; Python có `pip`. `requirements.txt`: `numpy>=2.0.0`, `opencv-python>=4.10.0`, `Pillow>=11.0.0`.
- Node.js/npm. `package.json` dùng `ag-psd`, `@huggingface/transformers`, `pngjs`, `tesseract.js`; setup script còn kiểm tra `onnxruntime-node`.
- Model files nằm trong `models/`. `setup_home_pc.bat` kiểm tra package nhưng không xác minh đầy đủ mọi weights.
- Adobe Photoshop được dùng mở PSD để QC; path mặc định trong server là cấu hình theo máy và có thể cần sửa `settings.json`.

Phiên audit chưa setup trên máy sạch. Việc cài package có thể cần mạng; local inference sau khi đã cài dependencies/weights không đồng nghĩa quá trình setup hoàn toàn offline.

## Cài dependencies

1. Mở `D:\AI_Design_Studio_V2`.
2. Chạy `setup_home_pc.bat`: script gọi `python -m pip install -r requirements.txt`, `npm install`, sau đó import-check Python/Node dependencies.
3. Xử lý lỗi thiếu Python/Node trong PATH hoặc Photoshop path theo đúng máy; không lưu API key dạng rõ trong repo.

## Khởi chạy

- Double-click `launch_studio.bat`, hoặc chạy `python run_studio.py` tại root.
- UI được mở bằng Edge/Chrome dạng app-window nếu tìm được browser. Backend bind `127.0.0.1:8788` (`http://127.0.0.1:8788`), chỉ loopback trên máy; không phải public web deployment.
- Đóng cửa sổ console chạy server để dừng ứng dụng. Không đổi binding sang `0.0.0.0` nếu chưa có yêu cầu và đánh giá bảo mật.

## Dữ liệu và QC

- Project lưu dưới `projects/<project_id>/`.
- Giữ ảnh gốc. Mở PSD trong Photoshop để kiểm tra; tự động kiểm tra cấu trúc không đồng nghĩa visual PASS.
- Local-first; chỉ sync GitHub theo yêu cầu người dùng.
- Quy chuẩn/audit: `docs/design_standards/README.md`.
