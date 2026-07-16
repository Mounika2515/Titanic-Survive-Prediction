# 🚢 Titanic Survival Prediction using Machine Learning

## 📌 Project Overview

The **Titanic Survival Prediction** project is a Machine Learning classification application that predicts whether a passenger would have survived the Titanic disaster based on passenger information.

The model is trained using the famous **Titanic dataset** from Kaggle and uses a **Random Forest Classifier** to make predictions. A user-friendly **Streamlit web application** allows users to enter passenger details and receive a survival prediction along with the probability of survival.

---

# 📖 Table of Contents

* Introduction
* Problem Statement
* Objectives
* Dataset
* Technologies Used
* Project Workflow
* Feature Engineering
* Machine Learning Model
* Model Evaluation
* Streamlit Application
* Project Structure
* Installation
* How to Run the Project
* Screenshots
* Future Enhancements
* Conclusion
* Author

---

# 📚 Introduction

The RMS Titanic sank on **15 April 1912** after colliding with an iceberg during its maiden voyage. More than **1500 passengers** lost their lives.

This project uses Machine Learning to analyze passenger information and predict whether a passenger would have survived.

---

# 🎯 Problem Statement

Build a Machine Learning model that predicts passenger survival using passenger details such as:

* Passenger Class
* Gender
* Age
* Fare
* Number of Family Members
* Embarkation Port

The final prediction is displayed through a Streamlit web application.

---

# 🎯 Objectives

* Understand data preprocessing techniques.
* Perform Exploratory Data Analysis (EDA).
* Handle missing values.
* Engineer useful features.
* Train a Machine Learning model.
* Evaluate model performance.
* Build an interactive Streamlit application.
* Deploy a complete ML project.

---

# 📂 Dataset

Dataset Source:

**Kaggle Titanic Dataset**

Files used:

* train.csv
* test.csv

Dataset contains passenger information including:

| Feature     | Description                |
| ----------- | -------------------------- |
| PassengerId | Passenger ID               |
| Survived    | Target Variable            |
| Pclass      | Passenger Class            |
| Name        | Passenger Name             |
| Sex         | Gender                     |
| Age         | Passenger Age              |
| SibSp       | Number of siblings/spouses |
| Parch       | Number of parents/children |
| Ticket      | Ticket Number              |
| Fare        | Ticket Fare                |
| Cabin       | Cabin Number               |
| Embarked    | Port of Embarkation        |

---

# 🛠 Technologies Used

Programming Language

* Python

Libraries

* Pandas
* NumPy
* Matplotlib
* Seaborn
* Scikit-learn
* Pickle
* Streamlit

IDE

* Jupyter Notebook
* VS Code

---

# 📊 Project Workflow

### Step 1

Import Libraries

↓

### Step 2

Load Dataset

↓

### Step 3

Data Exploration

↓

### Step 4

Data Cleaning

↓

### Step 5

Handle Missing Values

↓

### Step 6

Feature Engineering

↓

### Step 7

Encode Categorical Variables

↓

### Step 8

Split Dataset

↓

### Step 9

Train Random Forest Model

↓

### Step 10

Evaluate Model

↓

### Step 11

Save Model

↓

### Step 12

Build Streamlit Application

---

# 🧹 Data Preprocessing

The following preprocessing steps were performed:

* Removed unnecessary columns.
* Filled missing values in Age using the median.
* Filled missing values in Embarked using the mode.
* Dropped the Cabin column due to excessive missing values.
* Converted categorical values into numerical values.

---

# ⚙️ Feature Engineering

Additional features created:

### FamilySize

```python
FamilySize = SibSp + Parch + 1
```

This feature represents the total number of family members traveling together.

---

### IsAlone

```python
IsAlone = 1 if FamilySize == 1 else 0
```

Passengers traveling alone are assigned a value of **1**, otherwise **0**.

These engineered features improve model performance.

---

# 🤖 Machine Learning Model

Algorithm Used:

**Random Forest Classifier**

Reasons for choosing Random Forest:

* High Accuracy
* Reduces Overfitting
* Works well with structured datasets
* Handles nonlinear relationships effectively

---

# 📈 Model Evaluation

Evaluation Metrics:

* Accuracy Score
* Classification Report
* Confusion Matrix

Model Accuracy:

**82.12%**

---

# 🌐 Streamlit Application

The web application allows users to:

* Select Passenger Class
* Select Gender
* Enter Age
* Enter Fare
* Enter Family Details
* Select Embarkation Port

After clicking **Predict**, the application displays:

* Survival Prediction
* Survival Probability
* Non-survival Probability

---

# 📁 Project Structure

```text
Titanic-Survival-Prediction/
│
├── app.py
├── titanic_model.pkl
├── train.csv
├── notebook.ipynb
├── requirements.txt
├── README.md
└── images/
```

---

# ▶️ Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/Titanic-Survival-Prediction.git
```

Move to the project folder:

```bash
cd Titanic-Survival-Prediction
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

# ▶️ Run the Application

Start the Streamlit application:

```bash
streamlit run app.py
```

The application will open automatically in your browser.

---

# 📦 Required Libraries

```text
streamlit
pandas
numpy
matplotlib
seaborn
scikit-learn
pickle
```

---

# 📸 Screenshots

Add screenshots of:

* Home Page
* Prediction Page
* Prediction Result
* Model Accuracy
* Confusion Matrix

---

# 🚀 Future Enhancements

* Improve prediction accuracy using Hyperparameter Tuning.
* Add GridSearchCV for parameter optimization.
* Compare multiple Machine Learning models.
* Deploy the application on Streamlit Community Cloud.
* Add interactive visualizations.
* Improve UI with custom CSS.
* Include feature importance graphs.

---

# 📌 Learning Outcomes

Through this project, I learned:

* Data Cleaning
* Exploratory Data Analysis
* Feature Engineering
* Label Encoding
* Model Training
* Random Forest Classification
* Model Evaluation
* Streamlit Application Development
* Machine Learning Project Deployment

---

# ✅ Conclusion

This project demonstrates the complete Machine Learning workflow—from data preprocessing and feature engineering to model training and deployment. The Random Forest model achieved an accuracy of approximately **82.12%**, and the Streamlit application provides a simple interface for making predictions.

The project strengthened practical skills in data analysis, machine learning, model evaluation, and web application development.

---

# 👩‍💻 Author

**Mounika**

B.Tech – Computer Science and Engineering (AI & ML)

Machine Learning | Data Science | Artificial Intelligence
