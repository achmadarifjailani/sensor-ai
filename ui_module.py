import cv2

class UIOverlay:
    def draw_box_text(self, img, text, pos, color=(255, 255, 255), bg_color=(0, 0, 0), scale=0.7):
        """Menggambar teks dengan background kotak"""
        font = cv2.FONT_HERSHEY_SIMPLEX
        (w, h), _ = cv2.getTextSize(text, font, scale, 2)
        x, y = pos
        
        # Gambar kotak background
        cv2.rectangle(img, (x - 5, y - h - 10), (x + w + 5, y + 5), bg_color, -1)
        # Tulis teks
        cv2.putText(img, text, (x, y), font, scale, color, 2)

    def draw_hud(self, img, fingers, mic_status, user_text, bot_text):
        """Menggambar semua informasi ke layar"""
        
        # 1. Info Jari (Pojok Kiri Atas)
        self.draw_box_text(img, f"Jari: {fingers}", (30, 50), 
                           color=(0, 255, 0), bg_color=(50, 50, 50), scale=1.5)
        
        # 2. Info Status Mic
        warn_mic = (0, 255, 255) if "Mendengarkan" in mic_status else (0, 0, 255)
        self.draw_box_text(img, f"Mic: {mic_status}", (30, 100), 
                           color=warn_mic, scale=0.6)

        # 3. Chat Box (Bawah)
        # User
        self.draw_box_text(img, f"Anda : {user_text}", (30, 600), 
                           color=(0, 255, 0), scale=0.8)
        # Robot
        self.draw_box_text(img, f"Robot: {bot_text}", (30, 650), 
                           color=(0, 255, 255), scale=0.8)