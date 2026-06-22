import random
from .base_generator import BaseGenerator

class ScienceGenerator(BaseGenerator):
    def __init__(self):
        super().__init__()
        self.subject = "IPA"

    def generate(self, difficulty: str) -> dict:
        if difficulty == "Mudah":
            topic = "Gaya"
            questions = [
                ("Gaya tarik bumi yang menyebabkan benda jatuh ke bawah disebut gaya...?", "Gravitasi"),
                ("Alat yang digunakan untuk mengukur besar kecilnya gaya adalah...?", "Dinamometer"),
                ("Gaya yang timbul akibat dua permukaan benda saling bersentuhan dinamakan gaya...?", "Gesek")
            ]
        elif difficulty == "Sedang":
            topic = "Energi"
            questions = [
                ("Energi yang dimiliki oleh benda karena kedudukan atau posisinya disebut energi...?", "Potensial"),
                ("Perubahan energi yang terjadi pada panel surya saat menerima cahaya matahari adalah...?", "Energi cahaya menjadi energi listrik"),
                ("Energi yang tidak dapat diperbarui dan berasal dari fosil makhluk hidup contohnya adalah...?", "Minyak bumi")
            ]
        else:
            topic = "Gerak"
            v = random.randint(10, 30)
            t = random.randint(2, 5)
            s = v * t
            questions = [
                (f"Sebuah mobil bergerak dengan kecepatan tetap {v} m/s. Jarak yang ditempuh mobil selama {t} detik adalah... meter.", s),
                ("Kemampuan mendeteksi kondisi lingkungan menggunakan pantulan bunyi pada kelelawar disebut...?", "Ekolokasi"),
                ("Hukum Newton yang menyatakan bahwa aksi sama dengan minus reaksi adalah Hukum Newton ke...?", "3")
            ]

        q_item = random.choice(questions)
        return self.format_output(topic, difficulty, q_item[0], q_item[1])