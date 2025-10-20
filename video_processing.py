import cv2
from utils import draw_text_pil
import threading
from tkinter import messagebox, scrolledtext, filedialog
from PIL import Image, ImageTk
import tkinter as tk

def process_video(model, sign_types):
    def run():
        # Mở hộp thoại để chọn file video
        video_path = filedialog.askopenfilename(
            title="Chọn file video",
            filetypes=[("Video files", "*.mp4;*.avi;*.mov;*.mkv"), ("All files", "*.*")]
        )
        
        if not video_path:
            messagebox.showerror("Error", "Không có video nào được chọn.")
            return

        cap = cv2.VideoCapture(video_path)
        if not cap.isOpened():
            messagebox.showerror("Error", "Không thể mở video.")
            return

        # Tạo cửa sổ hiển thị video
        video_window = tk.Toplevel()
        video_window.title("Nhận dạng biển báo - Video")
        video_window.geometry("800x600")

        label_frame = tk.Frame(video_window, bg="black")
        label_frame.grid(row=0, column=0, padx=10, pady=10, sticky="w")

        label_text = tk.Label(label_frame, text="Biển báo: Không có đối tượng", fg="red", bg="black", font=("Arial", 12))
        label_text.pack(anchor='w')
        type_text = tk.Label(label_frame, text="Loại: Không có đối tượng", fg="red", bg="black", font=("Arial", 12))
        type_text.pack(anchor='w')

        # Khu vực hiển thị video
        video_label = tk.Label(video_window)
        video_label.grid(row=1, column=0, padx=10, pady=10)

        # Khu vực hiển thị kết quả nhận diện
        result_box = scrolledtext.ScrolledText(video_window, height=10, width=50)
        result_box.grid(row=1, column=1, padx=10, pady=10, sticky="n")
        result_box.insert(tk.END, "Đối tượng được nhận dạng:\n")

        def update_frame():
            ret, frame = cap.read()
            if not ret:
                # Khi video kết thúc, đóng cửa sổ và giải phóng tài nguyên
                messagebox.showinfo("Thông báo", "Video đã kết thúc.")
                cap.release()
                video_window.destroy()
                return

            try:
                results = model(frame)
            except Exception as e:
                messagebox.showerror("Error", f"Không thể xử lý khung hình: {e}")
                cap.release()
                video_window.destroy()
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
            else:
                # Không có đối tượng, đặt lại nội dung các nhãn và hộp kết quả
                label_text.config(text="Biển báo: Không có đối tượng")
                type_text.config(text="Loại: Không có đối tượng")
                result_box.insert(tk.END, "Không có đối tượng\n")

            # Chuyển đổi ảnh từ OpenCV sang PIL
            img_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            pil_image = Image.fromarray(img_rgb)
            img_tk = ImageTk.PhotoImage(pil_image)
            video_label.configure(image=img_tk)
            video_label.imgtk = img_tk

            # Lặp lại sau 30ms
            video_window.after(30, update_frame)

        # Bắt đầu cập nhật khung hình
        update_frame()

    threading.Thread(target=run).start()
