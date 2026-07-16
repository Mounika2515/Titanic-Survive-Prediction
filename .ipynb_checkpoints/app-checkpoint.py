import streamlit as st
import pandas as pd
import pickle

# Load the trained model
model = pickle.load(open("titanic_model.pkl", "rb"))

# Title
st.title("🚢 Titanic Survival Prediction")

st.write("Enter passenger details below:")

# User Inputs
Pclass = st.selectbox("Passenger Class", [1, 2, 3])

Sex = st.selectbox("Gender", ["Male", "Female"])

Age = st.number_input("Age", min_value=1, max_value=100, value=25)

SibSp = st.number_input("Number of Siblings/Spouse", min_value=0, max_value=10, value=0)

Parch = st.number_input("Number of Parents/Children", min_value=0, max_value=10, value=0)

Fare = st.number_input("Fare", min_value=0.0, value=32.0)

Embarked = st.selectbox("Embarked", ["C", "Q", "S"])

# -------------------------
# Encoding
# -------------------------

Sex = 1 if Sex == "Male" else 0

if Embarked == "C":
    Embarked = 0
elif Embarked == "Q":
    Embarked = 1
else:
    Embarked = 2

# -------------------------
# Feature Engineering
# -------------------------

FamilySize = SibSp + Parch + 1

IsAlone = 1 if FamilySize == 1 else 0

# -------------------------
# Prediction
# -------------------------

if st.button("Predict"):

    data = pd.DataFrame(
        [[
            Pclass,
            Sex,
            Age,
            SibSp,
            Parch,
            Fare,
            Embarked,
            FamilySize,
            IsAlone
        ]],
        columns=[
            "Pclass",
            "Sex",
            "Age",
            "SibSp",
            "Parch",
            "Fare",
            "Embarked",
            "FamilySize",
            "IsAlone"
        ]
    )

    prediction = model.predict(data)[0]
    probability = model.predict_proba(data)

    st.subheader("Prediction")

    if prediction == 1:
        st.success("🎉 Passenger Survived")
    else:
        st.error("❌ Passenger Did Not Survive")
