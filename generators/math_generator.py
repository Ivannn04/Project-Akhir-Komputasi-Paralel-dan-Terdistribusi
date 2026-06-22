import random
from .base_generator import BaseGenerator

class MathGenerator(BaseGenerator):
    def __init__(self):
        super().__init__()
        self.subject = "Matematika"

    def generate(self, difficulty: str):
        if difficulty == "Mudah":
            x = random.randint(1, 10)
            ans = random.randint(1, 10)
            b = random.randint(1, 10)
            c = (x * ans) + b
            return self.format_output("Aljabar Dasar", difficulty, f"Berapa nilai x dari persamaan: {x}x + {b} = {c}?", ans)
        elif difficulty == "Sedang":
            x = random.randint(10, 50)
            b = random.randint(10, 50)
            ans = random.randint(5, 20)
            c = (x * ans) - b
            return self.format_output("Aljabar Menengah", difficulty, f"Selesaikan persamaan berikut: {x}x - {b} = {c}", ans)
        else:
            x, y = random.randint(1,5), random.randint(1,5)
            ans_x, ans_y = random.randint(1,10), random.randint(1,10)
            c1 = (x * ans_x) + (y * ans_y)
            return self.format_output("Sistem Persamaan Linear", difficulty, f"Diketahui {x}x + {y}y = {c1}. Jika y = {ans_y}, berapa nilai x?", ans_x)