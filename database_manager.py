
import sqlite3
import json
from pathlib import Path
from contextlib import closing


# ==========================================
# 1. DATABASE PATH
# ==========================================

BASE_DIR = Path(__file__).resolve().parent

DATABASE_DIR = BASE_DIR / "database"

DATABASE_DIR.mkdir(exist_ok=True)

DATABASE_PATH = DATABASE_DIR / "career_history.db"


# ==========================================
# 2. CREATE DATABASE TABLE
# ==========================================

def initialize_database():

    with closing(sqlite3.connect(DATABASE_PATH)) as connection:

        connection.execute("""

            CREATE TABLE IF NOT EXISTS prediction_history (

                id INTEGER PRIMARY KEY AUTOINCREMENT,

                student_ratings TEXT NOT NULL,

                recommended_career TEXT NOT NULL,

                confidence REAL,

                top_careers TEXT NOT NULL,

                created_at TEXT DEFAULT CURRENT_TIMESTAMP

            )

        """)

        connection.commit()


# ==========================================
# 3. SAVE PREDICTION
# ==========================================

def save_prediction(
    student_data,
    career,
    confidence,
    top_careers
):

    initialize_database()

    with closing(sqlite3.connect(DATABASE_PATH)) as connection:

        cursor = connection.execute("""

            INSERT INTO prediction_history (

                student_ratings,

                recommended_career,

                confidence,

                top_careers

            )

            VALUES (?, ?, ?, ?)

        """, (

            json.dumps(student_data),

            career,

            confidence,

            json.dumps(top_careers)

        ))

        connection.commit()

        return cursor.lastrowid


# ==========================================
# 4. GET PREDICTION HISTORY
# ==========================================

def get_prediction_history():

    initialize_database()

    with closing(sqlite3.connect(DATABASE_PATH)) as connection:

        connection.row_factory = sqlite3.Row

        records = connection.execute("""

            SELECT *

            FROM prediction_history

            ORDER BY id DESC

            LIMIT 100

        """).fetchall()

        history = []

        for record in records:

            item = dict(record)

            item["student_ratings"] = json.loads(
                item["student_ratings"]
            )

            item["top_careers"] = json.loads(
                item["top_careers"]
            )

            history.append(item)

        return history


# ==========================================
# 5. INITIALIZE DATABASE
# ==========================================

if __name__ == "__main__":

    initialize_database()

    print("Database created successfully!")

    print("Database location:", DATABASE_PATH)
