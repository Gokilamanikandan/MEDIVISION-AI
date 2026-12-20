# 🏥 MediVision AI

### AI-Powered Disease Prediction & Healthcare Assistance System

\<p align="center">
&#x20; \<b>Smart Healthcare Solutions Powered by Artificial Intelligence\</b>
\</p>

\<p align="center">
&#x20; 🧠 Machine Learning • 🩺 Disease Prediction • 💻 Flask • 📊 Healthcare AI
\</p>

---

## 📌 About the Project

**MediVision AI** is an AI-powered healthcare assistance application developed using Python, Machine Learning, and Flask. It helps users explore possible diseases based on their symptoms and provides a simple digital platform for patient information management.

The system integrates a machine-learning model trained using the Multinomial Naive Bayes algorithm to classify diseases from symptom-related text data.

It also provides user authentication, a patient dashboard, medical image upload functionality, and a database structure for maintaining patient prediction information.

## ✨ Key Features

- 🔐 **User Authentication** – User registration and login functionality.
- 🏥 **Patient Dashboard** – Personalized dashboard for registered users.
- 🩺 **Disease Prediction** – Predict possible diseases based on symptoms.
- 🧠 **Machine Learning Model** – Uses Multinomial Naive Bayes classification.
- 🖼️ **Medical Image Upload** – Upload medical images through the application.
- 🗄️ **Database Management** – Stores user information and prediction records.
- 📋 **Prediction History** – Database structure for maintaining patient history.
- 💡 **Healthcare Assistance** – Provides a platform for basic health-related information.

## 🛠️ Technology Stack

| Technology              | Purpose                     |
| ----------------------- | --------------------------- |
| Python                  | Core programming            |
| Flask                   | Web application framework   |
| Scikit-learn            | Machine Learning            |
| Multinomial Naive Bayes | Disease classification      |
| CountVectorizer         | Symptom text processing     |
| SQLite                  | Database management         |
| Pandas                  | Dataset processing          |
| NumPy                   | Numerical operations        |
| OpenCV                  | Image processing dependency |
| TensorFlow              | Deep learning dependency    |
| Matplotlib              | Data visualization          |
| Joblib                  | Model saving and loading    |
| HTML, CSS               | Web interface               |

## 🤖 Machine Learning Model

MediVision AI uses a **Multinomial Naive Bayes classifier** to perform symptom-based disease classification.

**Model workflow:**

1. Load the disease dataset.
2. Extract symptom information.
3. Convert symptom text into numerical features using CountVectorizer.
4. Train the Naive Bayes classification model.
5. Save the trained model using Joblib.
6. Use the trained model for disease prediction.

**Dataset columns:**

- Symptom
- Disease

## 📂 Project Structure

```text
MediVision-AI/
│
├── app.py
├── database.py
├── database.db
├── train_model.py
├── disease_dataset.csv
├── requirements.txt
│
├── models/
│   └── disease_model.pkl
│
├── utils/
│   ├── ml_predict.py
│   ├── image_processing.py
│   └── prediction.py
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
├── README.md
├── CONTRIBUTING.md
└── LICENSE
```

## ⚙️ Installation & Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/your-username/MediVision-AI.git
```

### Step 2: Navigate to the Project Folder

```bash
cd MediVision-AI
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Environment

**Windows PowerShell:**

```powershell
venv\Scripts\Activate.ps1
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Train the Machine Learning Model

Create the models directory if it does not exist:

```bash
mkdir models
```

Run:

```bash
python train_model.py
```

The trained model will be saved as:

```text
models/disease_model.pkl
```

### Step 7: Run the Application

```bash
python app.py
```

*Note: Ensure the Flask application has its server startup configured and the required templates and utility modules are present before running.*

## 🗄️ Database

MediVision AI uses SQLite for data management.

The database structure includes:

**Users Table**

- User ID
- Full Name
- Email
- Mobile Number
- Password

**Predictions Table**

- Prediction ID
- Patient Name
- Age
- Gender
- Symptom
- Prediction
- Doctor
- Created At

## 🚀 Future Enhancements

- Advanced medical image classification.
- Deep-learning-based disease detection.
- Improved prediction accuracy.
- Doctor recommendation system.
- Downloadable patient reports.
- Interactive healthcare analytics dashboard.
- Cloud deployment and remote accessibility.
- Improved patient prediction history.

## ⚠️ Medical Disclaimer

MediVision AI is an educational and experimental software project. Its predictions are not medically validated diagnoses and should not be used to make medical decisions. Always consult a qualified healthcare professional for diagnosis and treatment.

## 🤝 Contributing

Contributions are welcome!

1. Fork the repository.
2. Create a new branch.
3. Make your changes.
4. Commit your changes.
5. Submit a Pull Request.

## 📜 License

This project is distributed under the MIT License. Refer to the `LICENSE` file for details.

## 👨‍💻 Developer

**GOKILAMANIKANDAN P**

Computer Science and Engineering Student

---

\<p align="center">   ⭐ If you like this project, don't forget to give it a star! \</p>

\<p align="center">   \*\*MediVision AI – Intelligent Healthcare Through Artificial Intelligence.\*\* 🏥 \</p>
