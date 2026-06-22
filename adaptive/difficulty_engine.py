class AdaptiveDifficultyEngine:
    @staticmethod
    def map_student_to_difficulty(student_score, study_time_hours):
        # Logika adaptif sederhana
        if student_score < 60 or study_time_hours < 2:
            return "Mudah" # Beginner
        elif 60 <= student_score <= 85:
            return "Sedang" # Intermediate
        else:
            return "Sulit" # Advanced