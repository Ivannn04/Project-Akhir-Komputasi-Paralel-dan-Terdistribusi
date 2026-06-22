import random
from .base_generator import BaseGenerator

class IndoGenerator(BaseGenerator):
    def __init__(self):
        super().__init__()
        self.subject = "Bahasa Indonesia"

    def generate(self, difficulty: str) -> dict:
        if difficulty == "Mudah":
            topic = "Teks Deskripsi"
            questions = [
                ("Teks yang bertujuan menggambarkan objek secara rinci dan subjektif disebut teks...?", "Deskripsi"),
                ("Ide pokok atau gagasan utama dalam sebuah paragraf biasanya terletak pada kalimat...?", "Utama"),
                ("Kata yang menunjukkan tindakan atau perbuatan dalam struktur kalimat disebut kata...?", "Kerja")
            ]
        elif difficulty == "Sedang":
            topic = "Teks Narasi"
            questions = [
                ("Struktur teks narasi yang berisi pengenalan tokoh, latar, dan jalannya cerita disebut...?", "Orientasi"),
                ("Bagian dalam cerita narasi di mana konflik mulai mencapai titik puncak disebut...?", "Komplikasi"),
                ("Sudut pandang di mana pengarang memposisikan dirinya sebagai tokoh utama menggunakan kata ganti 'Aku' disebut sudut pandang orang...?", "Pertama")
            ]
        else:
            topic = "Teks Eksplanasi"
            questions = [
                ("Teks yang menjelaskan tentang proses terjadinya suatu fenomena alam atau sosial disebut teks...?", "Eksplanasi"),
                ("Struktur teks eksplanasi yang berisi kesimpulan atau pandangan penulis atas fenomena disebut...?", "Interpretasi"),
                ("Konjungsi yang menunjukkan hubungan sebab-akibat dalam teks eksplanasi dinamakan konjungsi...?", "Kausalitas")
            ]

        q_item = random.choice(questions)
        return self.format_output(topic, difficulty, q_item[0], q_item[1])