# 🏥 MediVision AI

### AI-Powered Disease Prediction & Healthcare Assistance System

An AI-powered healthcare application that helps users explore preliminary disease predictions based on symptoms. It provides user registration, login, symptom-based prediction, medical image uploading, and healthcare assistance using Python, Flask, Machine Learning, and SQLite.

## 🚀 Project Overview

MediVision AI is designed to make preliminary healthcare information more accessible through Artificial Intelligence and Machine Learning.

Users can register and log in, enter symptoms to receive preliminary disease suggestions, upload medical images, and access the application dashboard.

The project uses the Multinomial Naive Bayes algorithm with Scikit-learn to train a disease prediction model based on symptom data.

## ✨ Key Features

- 🔐 **User Authentication** – User registration and login functionality.
- 🧠 **Disease Prediction** – Generate preliminary disease suggestions based on symptoms.
- 🤖 **Machine Learning** – Predictive model using Multinomial Naive Bayes.
- 🩻 **Medical Image Upload** – Upload medical images through the application.
- 📊 **Patient Dashboard** – Access application features through a dashboard.
- 🗄️ **Database Management** – Store user information and prediction-related records using SQLite.
- 👨‍⚕️ **Healthcare Assistance** – Provide preliminary health-related information.
- 🚪 **Session Management** – Manage user sessions and logout functionality.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Flask | Web application framework |
| Scikit-learn | Machine Learning model development |
| Multinomial Naive Bayes | Disease classification algorithm |
| CountVectorizer | Text feature extraction |
| Pandas | Dataset processing |
| NumPy | Numerical operations |
| SQLite | Database management |
| OpenCV | Image processing dependency |
| TensorFlow | Deep learning dependency |
| Matplotlib | Data visualization |
| Joblib | Model saving and loading |
| HTML & CSS | Frontend development |

## 📂 Project Structure

```text
MediVision-AI/
│
├── app.py
├── database.py
├── database.db
├── disease_dataset.csv
├── train_model.py
├── requirements.txt
│
├── models/
│   └── disease_model.pkl
│
├── templates/
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── predict.html
│   ├── upload.html
│   ├── result.html
│   └── contact.html
│
├── static/
│   └── uploads/
│
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/MediVision-AI.git
```

### 2. Navigate to the Project Folder

```bash
cd MediVision-AI
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

Windows PowerShell:

```powershell
venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Create a Models Directory

```powershell
mkdir models
```

### 7. Create the Database

```bash
python database.py
```

### 8. Train the Machine Learning Model

```bash
python train_model.py
```

### 9. Run the Application

```bash
python app.py
```

Open the application in your browser:

```text
http://127.0.0.1:5000/
```

## 📊 Dataset

The application uses `disease_dataset.csv` as its Machine Learning training dataset.

The dataset contains symptom information and corresponding disease labels.

The training process uses:

- **Symptom:** Input feature.
- **Disease:** Target label.
- **CountVectorizer:** Converts symptom text into numerical features.
- **Multinomial Naive Bayes:** Trains the disease classification model.

## 🎯 Project Objectives

1. Develop an AI-powered healthcare assistance application.
2. Provide preliminary symptom-based disease predictions.
3. Implement user registration and login functionality.
4. Enable medical image uploading.
5. Store user information using SQLite.
6. Apply Machine Learning for disease classification.
7. Build a simple and user-friendly healthcare interface.

## 🔮 Future Enhancements

- Advanced medical image classification.
- Deep Learning-based disease detection.
- Improved AI-powered symptom analysis.
- Patient prediction history dashboard.
- Doctor recommendation system.
- Medical report generation.
- Cloud deployment and API integration.

## 👨‍💻 Developer

**GOKILAMANIKANDAN P**

Computer Science and Engineering Student

**Interests:** Artificial Intelligence, Machine Learning, Python Development, Cloud Computing and Software Development.

## 📄 License

This project is licensed under the MIT License.

---

⭐ If you find this project useful, consider giving it a star on GitHub!

**🏥 MediVision AI – Empowering Healthcare with Artificial Intelligence.**
