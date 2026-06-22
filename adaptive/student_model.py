import random
from faker import Faker

class StudentModel:
    """Kelas untuk merepresentasikan model profil akademik siswa."""
    def __init__(self, student_id: str, name: str, current_score: float, study_time_hours: float, lms_activity_count: int):
        self.student_id = student_id
        self.name = name
        self.current_score = current_score
        self.study_time_hours = study_time_hours
        self.lms_activity_count = lms_activity_count

    def get_profile(self) -> dict:
        return {
            "student_id": self.student_id,
            "name": self.name,
            "current_score": self.current_score,
            "study_time_hours": self.study_time_hours,
            "lms_activity_count": self.lms_activity_count
        }

class VirtualStudentSimulator:
    """Kelas simulator untuk menghasilkan data massal siswa virtual (LMS Mock Data)."""
    def __init__(self):
        self.fake = Faker('id_ID')

    def generate_mock_students(self, count: int = 100) -> list:
        students = []
        for _ in range(count):
            student_id = f"STD-{random.randint(10000, 99999)}"
            name = self.fake.name()
            # Nilai berkisar 40.0 - 100.0
            current_score = round(random.uniform(40.0, 100.0), 2)
            # Waktu belajar berkisar 0.5 - 12.0 jam
            study_time_hours = round(random.uniform(0.5, 12.0), 1)
            # Aktivitas klik di LMS
            lms_activity_count = random.randint(5, 200)
            
            student = StudentModel(student_id, name, current_score, study_time_hours, lms_activity_count)
            students.append(student.get_profile())
        return students