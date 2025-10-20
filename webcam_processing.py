import cv2
from utils import draw_text_pil
import threading
from tkinter import messagebox, scrolledtext
from PIL import Image, ImageTk
import tkinter as tk

def process_webcam(model, sign_types):
    def run():
        cap = cv2.VideoCapture(0)
        if not cap.isOpened():
            messagebox.showerror("Error", "Không thể mở webcam.")
            return

        # Tạo cửa sổ hiển thị webcam
        webcam_window = tk.Toplevel()
        webcam_window.title("Nhận dạng biển báo - Webcam")
        webcam_window.geometry("800x600")

        label_frame = tk.Frame(webcam_window, bg="black")
        label_frame.grid(row=0, column=0, padx=10, pady=10, sticky="w")

        label_text = tk.Label(label_frame, text="Biển báo: Không có đối tượng", fg="red", bg="black", font=("Arial", 12))
        label_text.pack(anchor='w')
        type_text = tk.Label(label_frame, text="Loại: Không có đối tượng", fg="red", bg="black", font=("Arial", 12))
        type_text.pack(anchor='w')

        # Khu vực hiển thị webcam
        video_label = tk.Label(webcam_window)
        video_label.grid(row=1, column=0, padx=10, pady=10)

        # Khu vực hiển thị kết quả nhận diện
        result_box = scrolledtext.ScrolledText(webcam_window, height=10, width=50)
        result_box.grid(row=1, column=1, padx=10, pady=10, sticky="n")
        result_box.insert(tk.END, "Đối tượng được nhận dạng:\n")

        # Biến điều khiển
        stop_flag = [False]  # Dùng list để giữ tham chiếu mutable (có thể thay đổi)

        def update_frame():
            if stop_flag[0]:  # Kiểm tra cờ dừng
                cap.release()
                webcam_window.destroy()
                return

            ret, frame = cap.read()
            if not ret:
                messagebox.showerror("Error", "Không thể đọc khung hình từ webcam.")
                cap.release()
                webcam_window.destroy()
                return

            try:
                results = model(frame)
            except Exception as e:
                messagebox.showerror("Error", f"Không thể xử lý khung hình: {e}")
                cap.release()
                webcam_window.destroy()
                return

            all_labels = []
            all_types = []

            if results and results[0].boxes:
                for result in results[0].boxes:
                    class_id = int(result.cls)
                    name = model.names.get(class_id, "Không xác định")
                    all_labels.append(name)

                    sign_type = sign_types.get(str(class_id), "Không xác định")
                    all_types.append(sign_type)

                    x_min, y_min, x_max, y_max = map(int, result.xyxy[0])
                    cv2.rectangle(frame, (x_min, y_min), (x_max, y_max), (0, 255, 0), 2)

                # Cập nhật nhãn và loại biển báo
                label_text.config(text=f"Biển báo: {', '.join(all_labels)}")
                type_text.config(text=f"Loại: {', '.join(all_types)}")

                # Thêm kết quả mới vào khung kết quả mà không xóa nội dung cũ
                result_box.insert(tk.END, f"Biển báo: {', '.join(all_labels)}\n")
                result_box.insert(tk.END, f"Loại: {', '.join(all_types)}\n")

            # Chuyển đổi ảnh từ OpenCV sang PIL
            img_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            pil_image = Image.fromarray(img_rgb)
            img_tk = ImageTk.PhotoImage(pil_image)
            video_label.configure(image=img_tk)
            video_label.imgtk = img_tk

            # Lặp lại sau 30ms
            webcam_window.after(30, update_frame)

        def stop_webcam():
            stop_flag[0] = True  # Đặt cờ dừng thành True

        # Nút dừng webcam đặt bên cạnh khung kết quả nhận dạng
        stop_button = tk.Button(webcam_window, text="Dừng Webcam", command=stop_webcam)
        stop_button.grid(row=2, column=1, padx=10, pady=10, sticky="n")

        # Xử lý đóng cửa sổ
        webcam_window.protocol("WM_DELETE_WINDOW", stop_webcam)

        # Bắt đầu cập nhật khung hình
        update_frame()

    threading.Thread(target=run).start()
