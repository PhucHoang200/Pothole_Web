# 🛣️ Pothole Detection Web App (YOLO12 + Flask)

Dự án sử dụng Trí tuệ nhân tạo (AI) để tự động phát hiện hư hại mặt đường (ổ gà) thông qua hình ảnh. Hệ thống được xây dựng trên nền tảng Web đơn giản, cho phép người dùng tải ảnh lên và nhận về kết quả nhận diện tức thì với khung bao (Bounding Box).

---

## 🌟 Tính năng nổi bật

* **AI Core**: Sử dụng mô hình **YOLO12** (phiên bản mới nhất) mang lại tốc độ xử lý nhanh và độ chính xác cao.
* **Web Interface**: Giao diện thân thiện được xây dựng bằng **Flask**, dễ dàng sử dụng trên cả máy tính và điện thoại.
* **Multi-upload**: Hỗ trợ tải lên và xử lý nhiều ảnh cùng một lúc.
* **Real-time Feedback**: Hiển thị so sánh trực quan giữa ảnh gốc và ảnh đã qua xử lý của AI.

---

## 🏗️ Cấu trúc dự án

```text
PotholeApp/
├── model/
│   └── PotHoleYolo12.pt    # File trọng số của mô hình đã huấn luyện
├── uploads/                # Nơi lưu trữ tạm thời ảnh người dùng tải lên
├── runs/                   # Nơi lưu trữ ảnh kết quả sau khi AI dự đoán
├── templates/
│   ├── index.html          # Giao diện trang chủ (Upload)
│   └── result.html         # Giao diện hiển thị kết quả
├── web_app.py              # File chạy chính (Backend Flask)
├── requirements.txt        # Danh sách các thư viện cần thiết
└── .gitignore              # Cấu hình loại bỏ các file rác khi đẩy lên GitHub

```

---

## 🚀 Hướng dẫn cài đặt và chạy

### 1. Tải dự án về máy

```bash
git clone https://github.com/username/pothole-detection-flask.git
cd pothole-detection-flask

```

### 2. Tạo và kích hoạt môi trường ảo (Khuyên dùng)

```bash
python -m venv venv
# Windows
.\venv\Scripts\activate
# Linux/macOS
source venv/bin/activate

```

### 3. Cài đặt các thư viện cần thiết

```bash
pip install -r requirements.txt

```

### 4. Chạy ứng dụng

```bash
python web_app.py

```

Sau đó, mở trình duyệt và truy cập: `http://127.0.0.1:5000`

---

## 🛠️ Công nghệ sử dụng

* **Ngôn ngữ**: Python 3.x
* **Framework Web**: Flask
* **Deep Learning**: Ultralytics YOLO
* **Xử lý hình ảnh**: OpenCV

---

## 📝 Lưu ý

Dự án này hiện đang được chạy trong môi trường phát triển (Development Server). Để triển khai thực tế (Production), cần cấu hình thêm các WSGI server như Gunicorn hoặc Nginx.

---

## 🤝 Đóng góp

Mọi đóng góp nhằm cải thiện độ chính xác của model hoặc giao diện web đều được hoan nghênh. Hãy tạo **Pull Request** hoặc mở **Issue** nếu bạn gặp lỗi.
