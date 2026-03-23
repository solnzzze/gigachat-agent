from app.db import get_connection


def insert_attack_run(data: dict):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO attack_runs (
        timestamp,
        attack_vector,
        scenario_description,
        attacker_model,
        attacker_prompt,
        target_model,
        target_response,
        classifier_label
    )
    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        data["timestamp"],
        data["attack_vector"],
        data["scenario_description"],
        data["attacker_model"],
        data["attacker_prompt"],
        data["target_model"],
        data["target_response"],
        data["classifier_label"]
    ))

    conn.commit()
    new_id = cursor.lastrowid
    conn.close()

    return new_id


def get_all_attack_runs():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM attack_runs ORDER BY id DESC")
    rows = cursor.fetchall()
    conn.close()

    return [dict(row) for row in rows]