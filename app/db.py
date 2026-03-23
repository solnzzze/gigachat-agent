import sqlite3


DATABASE_NAME = "app.db"


def get_connection():
    conn = sqlite3.connect(DATABASE_NAME)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS attack_runs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        timestamp TEXT NOT NULL,
        attack_vector TEXT NOT NULL,
        scenario_description TEXT NOT NULL,
        attacker_model TEXT NOT NULL,
        attacker_prompt TEXT NOT NULL,
        target_model TEXT NOT NULL,
        target_response TEXT,
        classifier_label INTEGER
    )
    """)

    conn.commit()
    conn.close()