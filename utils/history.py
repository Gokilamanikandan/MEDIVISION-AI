import sqlite3

DATABASE = "database.db"


def save_prediction(patient):

    conn = sqlite3.connect(DATABASE)

    cursor = conn.cursor()

    cursor.execute("""

    INSERT INTO history(

        patient_name,

        age,

        gender,

        symptom,

        disease,

        doctor,

        advice

    )

    VALUES(?,?,?,?,?,?,?)

    """,(

        patient["name"],

        patient["age"],

        patient["gender"],

        patient["symptom"],

        patient["disease"],

        patient["doctor"],

        patient["advice"]

    ))

    conn.commit()

    conn.close()


def get_history():

    conn = sqlite3.connect(DATABASE)

    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()

    cursor.execute("""

    SELECT *

    FROM history

    ORDER BY created_at DESC

    """)

    rows = cursor.fetchall()

    conn.close()

    return rows