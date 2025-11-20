import cv2
import mediapipe as mp

class HandDetector:
    def __init__(self, detection_con=0.7):
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(max_num_hands=1, min_detection_confidence=detection_con)
        self.mp_draw = mp.solutions.drawing_utils

    def find_hands(self, img):
        """Mendeteksi tangan dan menggambar kerangka"""
        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        self.results = self.hands.process(img_rgb)
        
        if self.results.multi_hand_landmarks:
            for hand_lms in self.results.multi_hand_landmarks:
                self.mp_draw.draw_landmarks(img, hand_lms, self.mp_hands.HAND_CONNECTIONS)
        return img

    def count_fingers(self):
        """Menghitung jari"""
        jumlah = 0
        if self.results.multi_hand_landmarks:
            hand_lms = self.results.multi_hand_landmarks[0]
            ujung_jari = [8, 12, 16, 20]
            
            # Cek Jempol (Sumbu X)
            if hand_lms.landmark[4].x > hand_lms.landmark[3].x:
                jumlah += 1
            
            # Cek 4 Jari Lain (Sumbu Y)
            for id_ujung in ujung_jari:
                if hand_lms.landmark[id_ujung].y < hand_lms.landmark[id_ujung - 2].y:
                    jumlah += 1
        return jumlah