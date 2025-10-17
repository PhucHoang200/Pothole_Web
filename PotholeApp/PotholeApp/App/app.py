# import sys
# import os
# import shutil
# from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QPushButton, QFileDialog, QLabel, QScrollArea, QHBoxLayout
# from PyQt5.QtGui import QPixmap
# from PyQt5.QtCore import Qt
# from ultralytics import YOLO

# # Define project directory
# PROJECT_DIR = os.getcwd()

# # Load single YOLO model
# model = YOLO("model/PotHoleYolo12.pt")

# # Function to copy images to project directory
# def copy_images_to_project_dir(image_list, dest_dir):
#     os.makedirs(dest_dir, exist_ok=True)
#     copied_paths = []
#     for image_path in image_list:
#         dest_path = shutil.copy(image_path, dest_dir)
#         copied_paths.append(dest_path)
#     print(f"Copied {len(image_list)} images to {dest_dir}")
#     return copied_paths

# # Function to run predictions
# def run_predictions(model, image_paths):
#     # Remove previous prediction results
#     runs_dir = os.path.join(PROJECT_DIR, 'runs')
#     if os.path.exists(runs_dir):
#         shutil.rmtree(runs_dir)
#         print(f"Removed previous results in: {runs_dir}")
#     results = model.predict(image_paths, save=True)
#     return results

# # PyQt5 GUI Application
# class YOLOApp(QWidget):
#     def __init__(self):
#         super().__init__()
#         self.image_list = []
#         self.initUI()

#     def initUI(self):
#         self.setWindowTitle('YOLO Prediction GUI')
#         self.setGeometry(100, 100, 1000, 800)
#         layout = QVBoxLayout()

#         self.upload_button = QPushButton('Upload Images')
#         self.upload_button.clicked.connect(self.upload_images)
#         layout.addWidget(self.upload_button)

#         self.run_button = QPushButton('Run Predictions')
#         self.run_button.clicked.connect(self.run_predictions)
#         layout.addWidget(self.run_button)

#         self.reset_button = QPushButton('Reset')
#         self.reset_button.clicked.connect(self.reset_app)
#         layout.addWidget(self.reset_button)

#         self.scroll_area = QScrollArea()
#         self.scroll_widget = QWidget()
#         self.scroll_layout = QVBoxLayout()
#         self.scroll_widget.setLayout(self.scroll_layout)
#         self.scroll_area.setWidget(self.scroll_widget)
#         self.scroll_area.setWidgetResizable(True)
#         layout.addWidget(self.scroll_area)

#         self.setLayout(layout)

#     def upload_images(self):
#         files, _ = QFileDialog.getOpenFileNames(self, 'Select Images', '', 'Image Files (*.jpg *.jpeg *.png)')
#         if files:
#             self.image_list.extend(files)

#     def reset_app(self):
#         self.image_list = []
#         for i in reversed(range(self.scroll_layout.count())):
#             layout_item = self.scroll_layout.itemAt(i)
#             if layout_item is not None:
#                 item = self.scroll_layout.takeAt(i)
#                 widget = item.layout()
#                 if widget:
#                     while widget.count():
#                         child = widget.takeAt(0)
#                         if child.widget():
#                             child.widget().deleteLater()
#                     self.scroll_layout.removeItem(widget)
#         print("Application reset: image list and image widgets cleared.")

#     def run_predictions(self):
#         # Clear existing widgets in scroll_layout
#         while self.scroll_layout.count():
#             child = self.scroll_layout.takeAt(0)
#             if child.widget():
#                 child.widget().deleteLater()

#         if not self.image_list:
#             msg = 'No images selected! Please select or upload images.'
#             print(msg)
#             return

#         test_dir = os.path.join(PROJECT_DIR, 'test_images')
#         copied_images = copy_images_to_project_dir(self.image_list, test_dir)

#         results = run_predictions(model, copied_images)

#         for result in results:
#             orig_img_path = result.path

#             # Try both 'detect' and 'segment' prediction folders
#             possible_dirs = ["runs/segment/predict", "runs/detect/predict"]
#             pred_img_path = None
#             for d in possible_dirs:
#                 candidate = os.path.join(d, os.path.basename(result.path))
#                 if os.path.exists(candidate):
#                     pred_img_path = candidate
#                     break

#             if pred_img_path is None:
#                 msg = f"Prediction image not found for {result.path}"
#                 print(msg)
#                 continue

#             hbox = QHBoxLayout()

#             orig_pixmap = QPixmap(orig_img_path).scaled(400, 400, Qt.KeepAspectRatio)
#             orig_image = QLabel()
#             orig_image.setPixmap(orig_pixmap)
#             orig_image.setAlignment(Qt.AlignCenter)

#             pred_pixmap = QPixmap(pred_img_path).scaled(400, 400, Qt.KeepAspectRatio)
#             pred_image = QLabel()
#             pred_image.setPixmap(pred_pixmap)
#             pred_image.setAlignment(Qt.AlignCenter)

#             hbox.addWidget(orig_image)
#             hbox.addWidget(pred_image)

#             self.scroll_layout.addLayout(hbox)

# if __name__ == '__main__':
#     app = QApplication(sys.argv)
#     ex = YOLOApp()
#     ex.show()
#     sys.exit(app.exec_())
