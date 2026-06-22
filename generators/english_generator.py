import random
from .base_generator import BaseGenerator

class EnglishGenerator(BaseGenerator):
    def __init__(self):
        super().__init__()
        self.subject = "Bahasa Inggris"

    def generate(self, difficulty: str) -> dict:
        if difficulty == "Mudah":
            topic = "Vocabulary"
            questions = [
                ("What is the synonym of the word 'Happy'?", "Glad"),
                ("Complete the sentence: An apple a day keeps the ___ away.", "doctor"),
                ("What is the opposite of the word 'Dark'?", "Light")
            ]
        elif difficulty == "Sedang":
            topic = "Grammar"
            questions = [
                ("Complete the sentence: If it rains tomorrow, we ___ stay at home.", "will"),
                ("What is the past tense form of the verb 'Go'?", "went"),
                ("Complete the sentence: She has been living in Jakarta ___ 2020.", "since")
            ]
        else:
            topic = "Reading"
            questions = [
                ("Identify the main idea of a text discussing renewable energy: 'Solar and wind energy are crucial for reducing carbon emissions.' What is the focus?", "Renewable energy benefits"),
                ("What is the term for a word that sounds the same as another but has a different meaning?", "Homophone"),
                ("Complete the conditional sentence: If I had known about the test, I ___ studied harder.", "would have")
            ]

        q_item = random.choice(questions)
        return self.format_output(topic, difficulty, q_item[0], q_item[1])