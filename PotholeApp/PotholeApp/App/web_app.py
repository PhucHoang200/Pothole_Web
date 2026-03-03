import os
import shutil
from flask import Flask, request, render_template, send_from_directory
from ultralytics import YOLO

app = Flask(__name__)
# Đảm bảo đường dẫn tuyệt đối để tránh lỗi OneDrive
PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))

UPLOAD_DIR = os.path.join(PROJECT_DIR, "uploads")
# Theo log của bạn, YOLO lưu trực tiếp vào thư mục 'runs'
RUNS_DIR = os.path.join(PROJECT_DIR, "runs")

os.makedirs(UPLOAD_DIR, exist_ok=True)
model = YOLO(os.path.join(PROJECT_DIR, "model/PotHoleYolo12.pt"))

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        # 1. Xóa sạch thư mục runs cũ để tránh nhầm ảnh cũ
        if os.path.exists(RUNS_DIR):
            shutil.rmtree(RUNS_DIR, ignore_errors=True)
        os.makedirs(RUNS_DIR, exist_ok=True)

        files = request.files.getlist("images")
        pred_files = []

        for file in files:
            if file.filename == '': continue
            
            # 2. Lưu ảnh gốc
            filename = file.filename
            upload_path = os.path.join(UPLOAD_DIR, filename)
            file.save(upload_path)

            # 3. Chạy YOLO
            # Khi đặt name="runs" và project=PROJECT_DIR, YOLO lưu thẳng vào thư mục 'runs'
            results = model.predict(source=upload_path, save=True, project=PROJECT_DIR, name="runs", exist_ok=True)
            
            # 4. Lấy tên file thực tế (YOLO thường giữ nguyên tên nếu truyền path)
            yolo_saved_name = os.path.basename(results[0].path)

            pred_files.append({
                "orig": filename, 
                "pred": yolo_saved_name
            })

        return render_template("result.html", images=pred_files)
    return render_template("index.html")

@app.route("/uploads/<filename>")
def uploaded_file(filename):
    return send_from_directory(UPLOAD_DIR, filename)

# SỬA LẠI ROUTE NÀY ĐỂ TRỎ ĐÚNG VÀO THƯ MỤC 'runs'
@app.route("/runs/<filename>")
def runs_file(filename):
    # Trỏ trực tiếp vào thư mục RUNS_DIR (...\App\runs)
    return send_from_directory(RUNS_DIR, filename)

if __name__ == "__main__":
    app.run(debug=True)