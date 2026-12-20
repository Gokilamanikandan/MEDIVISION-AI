from flask import Flask
from flask_bcrypt import Bcrypt

app = Flask(__name__)

bcrypt = Bcrypt(app)
from utils.ml_predict import predict_disease
from utils.image_processing import predict_image
from utils.prediction import predict_disease

from flask import Flask, render_template, request, redirect, url_for, session, flash
import sqlite3
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)

app.secret_key = "medivision_secret_key"

UPLOAD_FOLDER = "static/uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


# ==========================
# Database
# ==========================

def create_database():

    conn = sqlite3.connect("database.db")

    cursor = conn.cursor()

    cursor.execute("""

    CREATE TABLE IF NOT EXISTS users(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        fullname TEXT,

        email TEXT UNIQUE,

        mobile TEXT,

        password TEXT

    )

    """)

    conn.commit()

    conn.close()


create_database()


# ==========================
# Home
# ==========================

@app.route("/")
def home():

    return render_template("index.html")


# ==========================
# Register
# ==========================

@app.route("/register", methods=["GET", "POST"])

def register():

    if request.method == "POST":

        fullname = request.form["fullname"]

        email = request.form["email"]

        mobile = request.form["mobile"]

        password = request.form["password"]

        conn = sqlite3.connect("database.db")

        cursor = conn.cursor()

        try:

            cursor.execute("""

            INSERT INTO users(fullname,email,mobile,password)

            VALUES(?,?,?,?)

            """,

            (fullname,email,mobile,password))

            conn.commit()

            flash("Registration Successful")

            return redirect(url_for("login"))

        except:

            flash("Email already exists.")

        conn.close()

    return render_template("register.html")


# ==========================
# Login
# ==========================

@app.route("/login", methods=["GET","POST"])

def login():

    if request.method=="POST":

        email=request.form["email"]

        password=request.form["password"]

        conn=sqlite3.connect("database.db")

        cursor=conn.cursor()

        cursor.execute("""

        SELECT * FROM users

        WHERE email=? AND password=?

        """,(email,password))

        user=cursor.fetchone()

        conn.close()

        if user:

            session["user"]=user[1]

            return redirect(url_for("dashboard"))

        else:

            flash("Invalid Login")

    return render_template("login.html")


# ==========================
# Dashboard
# ==========================

@app.route("/dashboard")

def dashboard():

    if "user" not in session:

        return redirect(url_for("login"))

    return render_template(

        "dashboard.html",

        username=session["user"]

    )


# ==========================
# Disease Prediction
# ==========================

@app.route("/predict", methods=["GET","POST"])

def predict():

    prediction=None

    if request.method=="POST":

        symptom=request.form["symptom"]

        if symptom=="Fever":

            prediction="Possible Viral Fever"

        elif symptom=="Cough":

            prediction="Possible Common Cold"

        elif symptom=="Headache":

            prediction="Possible Migraine"

        elif symptom=="Chest Pain":

            prediction="Possible Heart Condition"

        elif symptom=="Skin Rash":

            prediction="Possible Skin Allergy"

        else:

            prediction="Please consult a doctor."

    return render_template(

        "predict.html",

        prediction=prediction

    )


# ==========================
# Image Upload
# ==========================

@app.route("/upload", methods=["GET","POST"])

def upload():

    filename=None

    if request.method=="POST":

        image=request.files["image"]

        if image:

            filename=secure_filename(image.filename)

            image.save(

                os.path.join(

                    app.config["UPLOAD_FOLDER"],

                    filename

                )

            )

    return render_template(

        "upload.html",

        filename=filename

    )


# ==========================
# Result
# ==========================

@app.route("/result")

def result():

    return render_template("result.html")


# ==========================
# Contact
# ==========================

@app.route("/contact")

def contact():

    return render_template("contact.html")


# ==========================
# Logout
# ==========================

@app.route("/logout")

def logout():

    session.clear()

    return redirect(url_for("home"))


# ==========================
# Run Server
# ==========================

if __name__ == "__main__":
    
    
    
  patient = {

    "name": request.form["name"],

    "age": request.form["age"],

    "gender": request.form["gender"],

    "symptom": request.form["symptom"],

    "disease": result["disease"],

    "doctor": result["doctor"],

    "advice": result["advice"]

}

save_prediction(patient)  
