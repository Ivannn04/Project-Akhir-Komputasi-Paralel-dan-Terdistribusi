class Validator:
    @staticmethod
    def validate_batch(questions: list) -> list:
        valid_questions = []
        seen_questions = set()
        for q in questions:
            # Cek kosong
            if not q.get('question') or not q.get('answer'): continue
            # Cek duplikasi
            if q['question'] in seen_questions: continue
            
            seen_questions.add(q['question'])
            valid_questions.append(q)
        return valid_questions