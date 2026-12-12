
import os
import shutil
import sqlite3

DATABASE_FILE = "herhealth.db"
BACKUP_FILE = "herhealth_backup_before_menopause.db"


def migrate_menopause():
    if not os.path.exists(DATABASE_FILE):
        raise FileNotFoundError(f"Database not found: {DATABASE_FILE}")

    # Preserve the original database before migration
    if not os.path.exists(BACKUP_FILE):
        shutil.copy2(DATABASE_FILE, BACKUP_FILE)
        print("Database backup created successfully!")
    else:
        print("Existing menopause backup preserved.")

    connection = sqlite3.connect(DATABASE_FILE)
    cursor = connection.cursor()

    try:
        cursor.execute("PRAGMA table_info(health_assessments)")
        existing_columns = {row[1] for row in cursor.fetchall()}

        new_columns = {
            "menopause_stage": "TEXT",
            "menopause_symptoms": "JSON NOT NULL DEFAULT '[]'",
            "menopause_symptom_duration_months": "INTEGER",
            "menopause_treatment_status": "VARCHAR(100)",
            "menopause_medication_notes": "TEXT",
            "menopause_last_checkup_date": "DATE",
            "menopause_notes": "TEXT",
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
        print("\nMenopause migration completed successfully!")

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


if __name__ == "__main__":
    migrate_menopause()
