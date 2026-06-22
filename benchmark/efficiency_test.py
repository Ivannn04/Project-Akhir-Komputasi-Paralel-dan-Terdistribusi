import time
from core.scheduler import Scheduler
from database.sqlite_manager import SQLiteManager

class EfficiencyTest:
    """Engine pengujian efisiensi penskalaan worker terdistribusi."""
    def __init__(self, db_manager: SQLiteManager):
        self.db = db_manager
        self.scheduler = Scheduler(self.db)

    def execute_scaling_test(self, subject: str, total_questions: int = 5000) -> list:
        metrics = []
        worker_scenarios = [1, 2, 4, 8]
        
        # Jalankan Baseline Serial (1 Worker) untuk mendapatkan T_serial
        _, t_serial = self.scheduler.run_distributed_job(subject, total_questions, 1)
        
        for num_workers in worker_scenarios:
            if num_workers == 1:
                t_parallel = t_serial
            else:
                _, t_parallel = self.scheduler.run_distributed_job(subject, total_questions, num_workers)
            
            # Kalkulasi Formula Komputasi Paralel
            speedup = t_serial / t_parallel if t_parallel > 0 else 1.0
            efficiency = speedup / num_workers
            
            metric_entry = {
                "worker_count": num_workers,
                "execution_time": round(t_parallel, 4),
                "speedup": round(speedup, 2),
                "efficiency": round(efficiency, 2),
                "total_questions": total_questions
            }
            metrics.append(metric_entry)
            
            # Catat log metrik ke SQLite secara berkala
            self.db.insert_metric(num_workers, t_parallel, speedup, efficiency, total_questions)
            
        return metrics