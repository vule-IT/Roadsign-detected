# utils.py
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import os

# Hàm để vẽ văn bản có dấu lên frame (vị trí góc trái)
def draw_text_pil(frame, text1, text2, font_path="arial.ttf", font_size=20):
    frame_pil = Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
    draw = ImageDraw.Draw(frame_pil)
    # Tìm font theo đường dẫn
    if not os.path.isfile(font_path):
        try:
            font = ImageFont.load_default()
        except Exception:
            font = None
    else:
        try:
            font = ImageFont.truetype(font_path, font_size)
        except Exception:
            font = ImageFont.load_default()

    text_color = (255, 0, 0)  # Màu chữ đỏ

    # Dòng đầu tiên là "Biển báo: ..." từ kết quả nhận diện
    if font:
        draw.text((10, 10), text1, font=font, fill=text_color)
        draw.text((10, 40), text2, font=font, fill=text_color)
    else:
        draw.text((10, 10), text1, fill=text_color)
        draw.text((10, 40), text2, fill=text_color)
    
    frame = cv2.cvtColor(np.array(frame_pil), cv2.COLOR_RGB2BGR)
    return frame
