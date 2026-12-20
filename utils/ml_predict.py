# ==========================================
# MediVision AI
# Machine Learning Prediction Module
# ==========================================

import joblib
import os

# Model Path
MODEL_PATH = "models/disease_model.pkl"

# Load the trained model
if os.path.exists(MODEL_PATH):
    model = joblib.load(MODEL_PATH)
else:
    model = None


def predict_disease(symptom):
    """
    Predict disease using trained ML model.
    """

    if model is None:
        return {
            "success": False,
            "message": "Model file not found."
        }

    prediction = model.predict([symptom])[0]

    doctor = get_doctor(prediction)

    advice = get_advice(prediction)

    return {
        "success": True,
        "disease": prediction,
        "doctor": doctor,
        "advice": advice
    }


def get_doctor(disease):

    doctors = {

        "Viral Fever": "General Physician",

        "Dengue": "General Physician",

        "Typhoid": "General Physician",

        "Common Cold": "General Physician",

        "Bronchitis": "Pulmonologist",

        "Migraine": "Neurologist",

        "Sinusitis": "ENT Specialist",

        "Heart Disease": "Cardiologist",

        "Angina": "Cardiologist",

        "Skin Allergy": "Dermatologist",

        "Eczema": "Dermatologist",

        "Food Poisoning": "General Physician",

        "Gastroenteritis": "Gastroenterologist",

        "Cholera": "General Physician",

        "Arthritis": "Orthopedic Specialist",

        "Rheumatoid Arthritis": "Orthopedic Specialist",

        "Asthma": "Pulmonologist",

        "Pneumonia": "Pulmonologist",

        "Gastritis": "Gastroenterologist"

    }

    return doctors.get(disease, "General Physician")


def get_advice(disease):

    advice = {

        "Viral Fever": "Take rest and drink plenty of fluids.",

        "Dengue": "Consult a doctor immediately and stay hydrated.",

        "Typhoid": "Take prescribed antibiotics and drink clean water.",

        "Common Cold": "Take rest and drink warm fluids.",

        "Bronchitis": "Avoid smoking and consult a pulmonologist.",

        "Migraine": "Avoid stress and rest in a dark room.",

        "Sinusitis": "Use steam inhalation and consult an ENT specialist.",

        "Heart Disease": "Seek immediate medical attention.",

        "Angina": "Visit a cardiologist immediately.",

        "Skin Allergy": "Avoid allergens and consult a dermatologist.",

        "Eczema": "Keep the skin moisturized.",

        "Food Poisoning": "Drink ORS and stay hydrated.",

        "Gastroenteritis": "Drink plenty of water and ORS.",

        "Cholera": "Seek immediate medical treatment.",

        "Arthritis": "Exercise regularly and consult an orthopedic doctor.",

        "Rheumatoid Arthritis": "Consult a rheumatologist.",

        "Asthma": "Carry your inhaler and avoid dust.",

        "Pneumonia": "Consult a pulmonologist immediately.",

        "Gastritis": "Avoid spicy food."

    }

    return advice.get(
        disease,
        "Please consult a doctor."
    )