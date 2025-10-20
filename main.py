# main.py
from model_loader import load_model, load_sign_types
from gui import create_gui

# Load model and sign types
model = load_model()
sign_types = load_sign_types()

# Run the GUI only if model and sign_types are loaded successfully
if model and sign_types:
    # Run the GUI
    if __name__ == "__main__":
        create_gui(model, sign_types)
else:
    print("Không thể tải mô hình hoặc loại biển báo. Kiểm tra lại các file.")
