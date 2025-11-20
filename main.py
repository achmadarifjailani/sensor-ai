import cv2
# Import modul-modul buatan kita sendiri
from hand_module import HandDetector
from voice_module import VoiceAssistant
from ui_module import UIOverlay

def main():
    # --- SETUP ---
    # 1. Siapkan Modul
    detector = HandDetector()
    bot = VoiceAssistant()
    ui = UIOverlay()

    # 2. Siapkan Kamera (Ganti 0 ke 1 jika gelap)
    cap = cv2.VideoCapture(0)
    cap.set(3, 1280)
    cap.set(4, 720)

    # Variabel Status Robot
    last_reply = "Halo, sistem siap."
    bot.speak(last_reply)

    print("Sistem Berjalan... Tekan Q untuk keluar.")

    # --- LOOP UTAMA ---
    while True:
        success, img = cap.read()
        if not success:
            break

        # Mirror Image
        img = cv2.flip(img, 1)

        # A. Proses Tangan
        img = detector.find_hands(img)
        jari = detector.count_fingers()

        # B. Ambil Data Suara
        perintah = bot.get_command()
        status_mic = bot.status

        # C. LOGIKA UTAMA (Otak Program)
        if jari == 5 and "halo" in perintah:
            last_reply = "Halo Bos! Selamat pagi."
            bot.speak(last_reply)
            bot.clear_command() # Reset agar tidak mengulang

        elif jari == 1 and "lampu" in perintah:
            last_reply = "Menyalakan lampu ruangan."
            bot.speak(last_reply)
            bot.clear_command()

        elif jari == 2 and ("keluar" in perintah or "stop" in perintah):
            bot.speak("Sampai jumpa.")
            break

        # D. Gambar Tampilan (HUD)
        # Kita kirim semua data ke ui_module untuk digambar
        ui.draw_hud(img, jari, status_mic, perintah, last_reply)

        # Tampilkan
        cv2.imshow("AI Control System", img)
        
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()