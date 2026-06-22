import random

class TeacherRequestSimulation:
    """Simulator permintaan beban kerja masif dari Guru seluruh Indonesia."""
    def __init__(self):
        self.subjects = ["Matematika", "IPA", "Bahasa Indonesia", "Bahasa Inggris"]

    def generate_bulk_requests(self, total_teachers: int) -> list:
        """
        Pilihan total_teachers: 100, 500, 1000, 5000 guru virtual.
        Setiap permintaan meminta: 100, 500, atau 1000 soal secara berkala.
        """
        requests = []
        question_volumes = [100, 500, 1000]
        
        for i in range(total_teachers):
            req = {
                "request_id": f"REQ-{i+1:05d}",
                "teacher_name": f"Guru Virtual_{random.randint(100, 999)}",
                "subject": random.choice(self.subjects),
                "requested_questions_count": random.choice(question_volumes)
            }
            requests.append(req)
        return requests

    @staticmethod
    def calculate_target_load(requests: list) -> int:
        """Menghitung total beban akumulasi soal dari seluruh request."""
        return sum(req["requested_questions_count"] for req in requests)