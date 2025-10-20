# model_loader.py
import json
from ultralytics import YOLO
import os
from tkinter import messagebox

# Đường dẫn tới mô hình YOLOv8 và file JSON loại biển báo
model_path = 'best.pt'
json_path = 'loaibienbao.json'

# Tải mô hình YOLOv8
def load_model():
    if not os.path.exists(model_path):
        messagebox.showerror("Error", f"Không tìm thấy mô hình tại {model_path}")
        return None
    try:
        model = YOLO(model_path)
        return model
    except Exception as e:
        messagebox.showerror("Error", f"Lỗi khi tải mô hình: {e}")
        return None

# Tải loại biển báo từ file JSON
def load_sign_types():
    if not os.path.exists(json_path):
        messagebox.showerror("Error", f"Không tìm thấy file JSON tại {json_path}")
        return {}
    try:
        with open(json_path, 'r', encoding='utf-8') as f:
            sign_types = json.load(f)
        return sign_types
    except Exception as e:
        messagebox.showerror("Error", f"Lỗi khi tải file JSON: {e}")
        return {}
