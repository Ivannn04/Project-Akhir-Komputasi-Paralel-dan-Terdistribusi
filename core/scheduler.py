import ray
import pandas as pd
from .worker import generate_question_task
import time

class Aggregator:
    @staticmethod
    def merge_results(nested_list):
        flat_list = [item for sublist in nested_list for item in sublist]
        return pd.DataFrame(flat_list)

class Scheduler:
    def __init__(self, db_manager):
        self.db = db_manager

    def run_distributed_job(self, subject: str, total_questions: int, num_workers: int):
        if not ray.is_initialized():
            ray.init(ignore_reinit_error=True)
            
        start_time = time.time()
        
        # Pecah beban kerja
        chunk_size = total_questions // num_workers
        remainder = total_questions % num_workers
        chunks = [chunk_size] * num_workers
        if remainder > 0: chunks[0] += remainder
        
        # Distribusikan Task (Scatter)
        futures = [generate_question_task.remote(subject, amount) for amount in chunks]
        
        # Tunggu Eksekusi Selesai (Gather)
        results = ray.get(futures)
        
        # Agregasi
        df_final = Aggregator.merge_results(results)
        exec_time = time.time() - start_time
        
        # Simpan ke DB
        if not df_final.empty:
            self.db.insert_questions_bulk(df_final)
            
        return df_final, exec_time