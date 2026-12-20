import sqlite3

from matplotlib.widgets import Cursor

DATABASE_NAME = "database.db"

def create_database():

    conn = sqlite3.connect(DATABASE_NAME)

    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        fullname TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL,
        mobile TEXT NOT NULL,
        password TEXT NOT NULL
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS predictions(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        patient_name TEXT,
        age INTEGER,
        gender TEXT,
        symptom TEXT,
        prediction TEXT,
        doctor TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()

if __name__ == "__main__":
    create_database()
    print("Database Created Successfully.")
    
    
    # Create Prediction History Table

Cursor.execute ("""
CREATE TABLE IF NOT EXISTS history(

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    patient_name TEXT,

    age INTEGER,

    gender TEXT,

    symptom TEXT,

    disease TEXT,

    doctor TEXT,

    advice TEXT,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

)
""")