import sqlite3

DATABASE = "herhealth.db"

new_columns = {
    "pcos_diagnosis_status": "VARCHAR(30)",
    "pcos_symptoms": "JSON NOT NULL DEFAULT '[]'",
    "pcos_symptom_duration_months": "INTEGER",
    "pcos_treatment_status": "VARCHAR(30)",
    "pcos_medication_notes": "TEXT",
    "pcos_last_checkup_date": "DATE",
    "pcos_notes": "TEXT",
}

connection = sqlite3.connect(DATABASE)
cursor = connection.cursor()

try:
    existing_columns = {
        column[1]
        for column in cursor.execute(
            "PRAGMA table_info(health_assessments)"
        ).fetchall()
    }

    for column_name, column_type in new_columns.items():
        if column_name not in existing_columns:
            cursor.execute(
                f"ALTER TABLE health_assessments "
                f"ADD COLUMN {column_name} {column_type}"
            )
            print(f"Added: {column_name}")
        else:
            print(f"Already exists: {column_name}")

    connection.commit()
    print("PCOS database migration completed!")

except Exception:
    connection.rollback()
    raise

finally:
    connection.close()
