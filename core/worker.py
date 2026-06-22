import ray
from generators.math_generator import MathGenerator
# import generator lain di sini
from utils.validator import Validator
import random

@ray.remote
def generate_question_task(subject: str, amount: int):
    # Simulasi worker terdistribusi
    generator = MathGenerator() # Default fallback
    if subject == "Matematika": generator = MathGenerator()
    # Tambahkan mapping subject lain di sini
    
    difficulties = ["Mudah", "Sedang", "Sulit"]
    results = []
    
    for _ in range(amount):
        # Simulasi adaptif mengambil level random dari profil siswa virtual
        level = random.choice(difficulties)
        q = generator.generate(level)
        results.append(q)
        
    return Validator.validate_batch(results)