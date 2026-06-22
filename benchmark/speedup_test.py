from core.scheduler import Scheduler
from database.sqlite_manager import SQLiteManager
import ray

class BenchmarkEngine:
    def __init__(self):
        self.db = SQLiteManager()
        self.scheduler = Scheduler(self.db)

    def run_benchmark(self, total_questions=5000):
        results = []
        workers_to_test = [1, 2, 4, 8]
        
        # Eksekusi Serial (T_serial)
        _, t_serial = self.scheduler.run_distributed_job("Matematika", total_questions, 1)
        
        for w in workers_to_test:
            _, t_parallel = self.scheduler.run_distributed_job("Matematika", total_questions, w)
            speedup = t_serial / t_parallel
            efficiency = speedup / w
            results.append({"workers": w, "time": t_parallel, "speedup": speedup, "efficiency": efficiency})
            self.db.insert_metric(w, t_parallel, speedup, efficiency, total_questions)
            
        return results