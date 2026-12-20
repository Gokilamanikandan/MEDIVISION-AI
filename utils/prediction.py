# ==========================================
# MediVision AI
# Disease Prediction Module
# ==========================================

def predict_disease(symptom):

    symptom = symptom.strip().lower()

    diseases = {

        "fever": {
            "disease": "Viral Fever",
            "doctor": "General Physician",
            "medicine": "Paracetamol (Doctor's Advice)",
            "precaution": "Drink plenty of water and take rest."
        },

        "cough": {
            "disease": "Common Cold",
            "doctor": "General Physician",
            "medicine": "Cough Syrup (Doctor's Advice)",
            "precaution": "Drink warm water and avoid cold foods."
        },

        "headache": {
            "disease": "Migraine",
            "doctor": "Neurologist",
            "medicine": "Pain Relief Medicine",
            "precaution": "Take rest in a quiet room."
        },

        "stomach pain": {
            "disease": "Gastritis",
            "doctor": "Gastroenterologist",
            "medicine": "Antacid",
            "precaution": "Avoid spicy food."
        },

        "vomiting": {
            "disease": "Food Poisoning",
            "doctor": "General Physician",
            "medicine": "ORS Solution",
            "precaution": "Drink plenty of fluids."
        },

        "diarrhea": {
            "disease": "Gastroenteritis",
            "doctor": "General Physician",
            "medicine": "ORS + Doctor Consultation",
            "precaution": "Avoid oily food."
        },

        "skin rash": {
            "disease": "Skin Allergy",
            "doctor": "Dermatologist",
            "medicine": "Anti-Allergy Cream",
            "precaution": "Keep skin clean."
        },

        "joint pain": {
            "disease": "Arthritis",
            "doctor": "Orthopedic Specialist",
            "medicine": "Pain Relief Tablets",
            "precaution": "Avoid heavy work."
        },

        "chest pain": {
            "disease": "Heart Disease",
            "doctor": "Cardiologist",
            "medicine": "Immediate Medical Attention",
            "precaution": "Visit the nearest hospital immediately."
        },

        "shortness of breath": {
            "disease": "Asthma",
            "doctor": "Pulmonologist",
            "medicine": "Inhaler (Doctor's Advice)",
            "precaution": "Avoid dust and smoke."
        }

    }

    if symptom in diseases:
        return diseases[symptom]

    return {

        "disease": "Unknown Disease",

        "doctor": "General Physician",

        "medicine": "Consult Doctor",

        "precaution": "Further medical examination is required."

    }