import pandas as pd
import numpy as np
import pickle
import streamlit as st
from streamlit_option_menu import option_menu






diabetes = pickle.load(open("F:\\multiple_disease_prediction-master\\notebook_files\\diabetes_model.sav", "rb"))

with st.sidebar:
    selected = option_menu("Multiple Disease Prediction System using Machine Learning",

                           ["Diabetes Prediction",
                            "Heart Disese Prediction",
                            "Lung Cancer Prediction"],

                           icons=["activity", "heart-fill", "people-fill",
                                  "gender-female" "apple"],

                           default_index=0)




if (selected == "Diabetes Prediction"):

    # page title
    st.title("Diabetes Prediction using Machine Learning")

    # getting the input data from the user
    col1, col2, col3 = st.columns(3)

    with col1:
        Pregnancies = st.text_input("Number of Pregnancies")

    with col2:
        Glucose = st.text_input("Glucose Level")

    with col3:
        BloodPressure = st.text_input("Blood Pressure Value")

    with col1:
        SkinThickness = st.text_input("Skin Thickness Value")

    with col2:
        Insulin = st.text_input("Insulin Level")

    with col3:
        BMI = st.text_input("BMI Value")

    with col1:
        DiabetesPedigreeFunction = st.text_input("Diabetes Pedigree Function Value")

    with col2:
        Age = st.text_input("Age of the Person")

    # code for Prediction
    diabetes_diagnosis = " "

    # creating a button for Prediction
    if st.button("Diabetes Test Result"):
        # Ensure inputs are converted to numeric types
        try:
            Pregnancies = float(Pregnancies)
            Glucose = float(Glucose)  # Glucose is used here instead of 'a'
            BloodPressure = float(BloodPressure)
            SkinThickness = float(SkinThickness)
            Insulin = float(Insulin)
            BMI = float(BMI)
            DiabetesPedigreeFunction = float(DiabetesPedigreeFunction)
            Age = int(Age)  # Age is directly referenced
        except ValueError:
            st.error("Please provide valid numeric inputs.")
            st.stop()
        
        recommendations = {
            'reason': '',
            'reduce': '',
            'protect': '',
            'treatment': ''
        }
        
        # Perform diabetes prediction (assuming model 'diabetes' exists)
        diabetes_prediction = diabetes.predict([[Pregnancies, Glucose, BloodPressure, SkinThickness, Insulin, BMI, DiabetesPedigreeFunction, Age]])

        if (diabetes_prediction[0] == 0):
            diabetes_diagnosis = "You have no Diabetes."
            if Glucose > 140:
                recommendations['reason'] += "High glucose levels indicate potential insulin resistance. "
                recommendations['reduce'] += "You should aim to reduce sugar and carb intake. Exercise regularly. "
                recommendations['protect'] += "Monitor blood sugar levels regularly and follow a low-glycemic diet. "
                recommendations['treatment'] += "Consult a doctor for possible insulin therapy or medications like Metformin. "
        
        # BMI-based recommendation (fix: using 'BMI' instead of 'b')
            if BMI > 30:
                recommendations['reason'] += "Your BMI suggests obesity, which is a major risk factor for diabetes. "
                recommendations['reduce'] += "Try to lose weight through diet control and physical activity. "
                recommendations['protect'] += "Aim to maintain a balanced diet rich in fiber and low in refined carbohydrates. "
                recommendations['treatment'] += "Seek advice on weight management and medication if necessary. "
        
        # Age-based recommendation (using 'Age' directly)
            if Age > 45:
                recommendations['reason'] += "Your age puts you at a higher risk of developing diabetes. "
                recommendations['reduce'] += "Stay physically active, manage your diet, and monitor glucose levels. "
                recommendations['protect'] += "Regular health check-ups can help detect early signs of complications. "
                recommendations['treatment'] += "Your doctor may recommend medications to control blood sugar if necessary. "
        
        else:
            diabetes_diagnosis = "You have Diabetes."
            if Glucose > 140:
               recommendations['reason'] += "High glucose levels indicate potential insulin resistance. "
               recommendations['reduce'] += "You should aim to reduce sugar and carb intake. Exercise regularly. "
               recommendations['protect'] += "Monitor blood sugar levels regularly and follow a low-glycemic diet. "
               recommendations['treatment'] += "Consult a doctor for possible insulin therapy or medications like Metformin. "
        
             # BMI-based recommendation (fix: using 'BMI' instead of 'b')
            if BMI > 30:
               recommendations['reason'] += "Your BMI suggests obesity, which is a major risk factor for diabetes. "
               recommendations['reduce'] += "Try to lose weight through diet control and physical activity. "
               recommendations['protect'] += "Aim to maintain a balanced diet rich in fiber and low in refined carbohydrates. "
               recommendations['treatment'] += "Seek advice on weight management and medication if necessary. "
        
        # Age-based recommendation (using 'Age' directly)
            if Age > 45:
               recommendations['reason'] += "Your age puts you at a higher risk of developing diabetes. "
               recommendations['reduce'] += "Stay physically active, manage your diet, and monitor glucose levels. "
               recommendations['protect'] += "Regular health check-ups can help detect early signs of complications. "
               recommendations['treatment'] += "Your doctor may recommend medications to control blood sugar if necessary. "
    # Display result
        st.success(diabetes_diagnosis)

        # Display recommendations
        st.subheader("Personalized Recommendations for Diabetes")
        st.write("**Reason for Diagnosis:** ", recommendations['reason'])
        st.write("**How to Reduce the Risk/Impact:** ", recommendations['reduce'])
        st.write("**How to Protect from the Disease:** ", recommendations['protect'])
        st.write("**Treatment Recommendations:** ", recommendations['treatment'])

    
