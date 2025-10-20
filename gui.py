import tkinter as tk
from tkinter import PhotoImage, Label, messagebox
from image_processing import process_image
from video_processing import process_video
from webcam_processing import process_webcam
import os

def create_gui(model, sign_types):
    root = tk.Tk()
    root.title("Nhận dạng biển báo giao thông")
    root.geometry("500x400")  # Tăng kích thước cửa sổ

    # Tiêu đề
    title_label = Label(root, text="Nhận dạng biển báo giao thông", font=("Arial", 18, "bold"))
    title_label.pack(pady=20)  # Khoảng cách trên dưới

    # Tải các biểu tượng và thay đổi kích thước
    try:
        icon_image_path = os.path.join('assets', 'icon', 'icon-image.png')
        icon_video_path = os.path.join('assets', 'icon', 'icon-video.png')
        icon_webcam_path = os.path.join('assets', 'icon', 'icon-webcam.png')

        icon_image = PhotoImage(file=icon_image_path).subsample(10, 10)
        icon_video = PhotoImage(file=icon_video_path).subsample(10, 10)
        icon_webcam = PhotoImage(file=icon_webcam_path).subsample(10, 10)
    except Exception as e:
        messagebox.showerror("Error", f"Không thể tải icon: {e}")
        root.destroy()
        return

    # Tạo các nút với kích thước cố định và đặt các biểu tượng
    btn_image = tk.Button(root, text="Chọn Hình Ảnh", image=icon_image, compound="left",
                          width=200, height=50,  # Cố định kích thước nút lớn hơn
                          command=lambda: process_image(model, sign_types))
    btn_image.pack(pady=10)

    btn_video = tk.Button(root, text="Chọn Video", image=icon_video, compound="left",
                          width=200, height=50,  # Cố định kích thước nút lớn hơn
                          command=lambda: process_video(model, sign_types))
    btn_video.pack(pady=10)

    btn_webcam = tk.Button(root, text="Mở Webcam", image=icon_webcam, compound="left",
                           width=200, height=50,  # Cố định kích thước nút lớn hơn
                           command=lambda: process_webcam(model, sign_types))
    btn_webcam.pack(pady=10)

    # Giữ tham chiếu đến các hình ảnh để tránh bị xóa bộ nhớ
    btn_image.image = icon_image
    btn_video.image = icon_video
    btn_webcam.image = icon_webcam

    root.mainloop()
