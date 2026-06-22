from abc import ABC, abstractmethod
import uuid
from datetime import datetime

class BaseGenerator(ABC):
    def __init__(self):
        self.subject = "General"

    @abstractmethod
    def generate(self, difficulty: str) -> dict:
        pass

    def format_output(self, topic, difficulty, question, answer):
        return {
            "id": str(uuid.uuid4()),
            "subject": self.subject,
            "topic": topic,
            "difficulty": difficulty,
            "question": question,
            "answer": str(answer),
            "generated_at": datetime.now().isoformat()
        }