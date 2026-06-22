import sqlite3
import pandas as pd

class SQLiteManager:
    def __init__(self, db_name="edu_system.db"):
        self.db_name = db_name
        self._init_db()

    def _init_db(self):
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute('''CREATE TABLE IF NOT EXISTS questions (
                                id TEXT PRIMARY KEY, subject TEXT, topic TEXT,
                                difficulty TEXT, question TEXT, answer TEXT, generated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)''')
            cursor.execute('''CREATE TABLE IF NOT EXISTS performance_metrics (
                                id INTEGER PRIMARY KEY AUTOINCREMENT, worker_count INTEGER,
                                execution_time REAL, speedup REAL, efficiency REAL, total_questions INTEGER, created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)''')
            conn.commit()

    def insert_questions_bulk(self, df):
        with sqlite3.connect(self.db_name) as conn:
            df.to_sql('questions', conn, if_exists='append', index=False)

    def insert_metric(self, workers, time, speedup, efficiency, total):
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute("INSERT INTO performance_metrics (worker_count, execution_time, speedup, efficiency, total_questions) VALUES (?, ?, ?, ?, ?)",
                           (workers, time, speedup, efficiency, total))
            conn.commit()

    def get_all_questions(self):
        with sqlite3.connect(self.db_name) as conn:
            return pd.read_sql_query("SELECT * FROM questions", conn)
            
    def get_metrics(self):
        with sqlite3.connect(self.db_name) as conn:
            return pd.read_sql_query("SELECT * FROM performance_metrics", conn)