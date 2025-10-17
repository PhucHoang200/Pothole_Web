import os
import shutil
from flask import Flask, request, render_template, send_from_directory
from ultralytics import YOLO

app = Flask(__name__)
PROJECT_DIR = os.getcwd()

UPLOAD_DIR = os.path.join(PROJECT_DIR, "uploads")
os.makedirs(UPLOAD_DIR, exist_ok=True)

# Load YOLO model
model = YOLO("model/PotHoleYolo12.pt")

def copy_images_to_project_dir(image_list, dest_dir):
    os.makedirs(dest_dir, exist_ok=True)
    copied_paths = []
    for image_path in image_list:
        filename = os.path.basename(image_path)
        dest_path = os.path.join(dest_dir, filename)
        shutil.copy(image_path, dest_path)
        copied_paths.append(dest_path)
    return copied_paths

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        # Xoá runs cũ để sạch thư mục
        runs_dir = os.path.join(PROJECT_DIR, "runs")
        if os.path.exists(runs_dir):
            shutil.rmtree(runs_dir)

        # Upload ảnh
        files = request.files.getlist("images")
        filepaths = []
        for file in files:
            filepath = os.path.join(UPLOAD_DIR, file.filename)
            file.save(filepath)
            filepaths.append(filepath)

        # Chạy YOLO
        results = model.predict(filepaths, save=True)

        # Xác định thư mục kết quả (detect/segment)
        possible_dirs = ["runs/detect/predict", "runs/segment/predict"]
        pred_dir = None
        for d in possible_dirs:
            if os.path.exists(d):
                pred_dir = d
                break

        if not pred_dir:
            return "Không tìm thấy ảnh dự đoán!"

        pred_files = []
        for r in results:
            fname = os.path.basename(r.path)
            pred_files.append({
                "orig": os.path.join("uploads", fname),
                "pred": os.path.join(pred_dir, fname)
            })

        return render_template("result.html", images=pred_files)

    return render_template("index.html")

@app.route("/uploads/<filename>")
def uploaded_file(filename):
    return send_from_directory("uploads", filename)

@app.route("/runs/<path:filename>")
def runs_file(filename):
    return send_from_directory("runs", filename)

if __name__ == "__main__":
    app.run(debug=True)
