import speech_recognition as sr
import pyttsx3
import threading

class VoiceAssistant:
    def __init__(self):
        # Setup Speaker
        self.engine = pyttsx3.init()
        self.engine.setProperty('rate', 150)
        
        # Setup Mic
        self.recognizer = sr.Recognizer()
        self.current_text = ""      # Teks yang didengar
        self.status = "Standby"     # Status mic untuk ditampilkan di layar
        self.is_running = True
        
        # Jalankan thread background otomatis
        self.thread = threading.Thread(target=self._listen_loop)
        self.thread.daemon = True
        self.thread.start()

    def speak(self, text):
        """Robot bicara"""
        self.engine.say(text)
        self.engine.runAndWait()

    def _listen_loop(self):
        """Proses mendengar di background"""
        with sr.Microphone() as source:
            self.recognizer.adjust_for_ambient_noise(source)
            while self.is_running:
                try:
                    self.status = "Mendengarkan..."
                    audio = self.recognizer.listen(source, timeout=None, phrase_time_limit=4)
                    
                    self.status = "Memproses..."
                    try:
                        text = self.recognizer.recognize_google(audio, language="id-ID")
                        self.current_text = text.lower()
                    except:
                        pass # Hening/Gagal paham
                except:
                    pass

    def get_command(self):
        """Ambil teks perintah lalu kosongkan kembali"""
        cmd = self.current_text
        # Kita tidak mengosongkan cmd disini agar teks tetap tampil di layar
        # Logika reset ada di main.py
        return cmd
    
    def clear_command(self):
        self.current_text = "..."