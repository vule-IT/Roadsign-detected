import cv2
from tkinter import filedialog, messagebox, scrolledtext
from utils import draw_text_pil
import threading
from PIL import Image, ImageTk
import tkinter as tk

def process_image(model, sign_types):
    def run():
        img_path = filedialog.askopenfilename(filetypes=[("Image Files", "*.jpg;*.jpeg;*.png")])
        if img_path:
            img = cv2.imread(img_path)
            if img is None:
                messagebox.showerror("Error", "Không thể tải ảnh. Vui lòng chọn lại.")
                return
            try:
                results = model(img)
            except Exception as e:
                messagebox.showerror("Error", f"Không thể xử lý ảnh: {e}")
                return

            all_labels = []
            all_types = []

            # Tạo giao diện hiển thị kết quả
            result_window = tk.Toplevel()
            result_window.title("Nhận Dạng Hình Ảnh")  # Thay đổi tiêu đề
            result_window.geometry("600x800")

            # Thêm tiêu đề
            title_label = tk.Label(result_window, text="Nhận Dạng Hình Ảnh", font=("Arial", 16), bg="black", fg="white")
            title_label.pack(pady=10)

            label_frame = tk.Frame(result_window, bg="black")
            label_frame.pack(pady=10)

            label_text = tk.Label(label_frame, text="Biển báo: Không có đối tượng", fg="red", bg="black", font=("Arial", 12))
            label_text.pack(anchor='w')
            type_text = tk.Label(label_frame, text="Loại: Không có đối tượng", fg="red", bg="black", font=("Arial", 12))
            type_text.pack(anchor='w')

            # Khu vực hiển thị ảnh
            img_label = tk.Label(result_window)
            img_label.pack(pady=10)

            # Khung cho nút và khung kết quả
            bottom_frame = tk.Frame(result_window)
            bottom_frame.pack(pady=10)

            # Khu vực hiển thị kết quả nhận diện
            result_box = scrolledtext.ScrolledText(bottom_frame, height=5, width=40)
            result_box.pack(side=tk.LEFT, padx=5)
            result_box.insert(tk.END, "Đối tượng được nhận dạng:\n")

            def update_display(results, img):
                # Xóa thông tin cũ trước khi hiển thị kết quả mới
                all_labels.clear()
                all_types.clear()
                label_text.config(text="Biển báo: Không có đối tượng")
                type_text.config(text="Loại: Không có đối tượng")
                result_box.delete(1.0, tk.END)
                result_box.insert(tk.END, "Đối tượng được nhận dạng:\n")

                if results and results[0].boxes:
                    for result in results[0].boxes:
                        class_id = int(result.cls)
                        name = model.names.get(class_id, "Không xác định")
                        all_labels.append(name)

                        sign_type = sign_types.get(str(class_id), "Không xác định")
                        all_types.append(sign_type)

                        x_min, y_min, x_max, y_max = map(int, result.xyxy[0])
                        cv2.rectangle(img, (x_min, y_min), (x_max, y_max), (0, 255, 0), 2)

                    # Cập nhật nhãn và loại biển báo
                    label_text.config(text=f"Biển báo: {', '.join(all_labels)}")
                    type_text.config(text=f"Loại: {', '.join(all_types)}")
                    result_box.insert(tk.END, f"Biển báo: {', '.join(all_labels)}\n")
                    result_box.insert(tk.END, f"Loại: {', '.join(all_types)}\n")

                # Chuyển đổi ảnh từ OpenCV sang PIL
                img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
                pil_image = Image.fromarray(img_rgb)

                # Đặt kích thước mặc định cho hình ảnh
                pil_image = pil_image.resize((500, 400), Image.LANCZOS)
                img_tk = ImageTk.PhotoImage(pil_image)
                img_label.configure(image=img_tk)
                img_label.image = img_tk

            update_display(results, img)

            # Thêm nút "Ảnh khác" bên cạnh khung kết quả
            def select_new_image():
                # Xử lý chọn ảnh mới
                new_img_path = filedialog.askopenfilename(filetypes=[("Image Files", "*.jpg;*.jpeg;*.png")])
                if new_img_path:
                    img = cv2.imread(new_img_path)
                    if img is None:
                        messagebox.showerror("Error", "Không thể tải ảnh mới. Vui lòng chọn lại.")
                        return
                    try:
                        results = model(img)
                    except Exception as e:
                        messagebox.showerror("Error", f"Không thể xử lý ảnh mới: {e}")
                        return

                    # Cập nhật hiển thị với ảnh mới
                    update_display(results, img)

            btn_new_image = tk.Button(bottom_frame, text="Ảnh khác", command=select_new_image)
            btn_new_image.pack(side=tk.LEFT, padx=5)  # Đặt nút kế bên khung kết quả

    threading.Thread(target=run).start()
