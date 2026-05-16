import pandas as pd
import numpy as np
import pickle
import streamlit as st
from streamlit_option_menu import option_menu


heart_disease = pickle.load(open("F:\\multiple_disease_prediction-master\\notebook_files\\heart_disease_model.sav","rb"))

# sidebar for navigation

with st.sidebar:
    selected = option_menu("Multiple Disease Prediction System using Machine Learning",

                           ["Diabetes Prediction",
                            "Heart Disese Prediction",
                            "Lung Cancer Prediction"],

                           icons=["activity", "heart-fill","apple"],

                           default_index=0)


# Heart Disease Prediction Page:

if (selected == "Heart Disese Prediction"):

    # page title
    st.title("Heart Disease Prediction using Machine Learning")

    # getting the input data from the user
    col1, col2, col3 = st.columns(3)

    with col1:
        age = st.number_input("Age")

    with col2:
        sex = st.number_input("Sex")

    with col3:
        cp = st.number_input("Chest Pain Types")

    with col1:
        trestbps = st.number_input("Resting Blood Pressure")

    with col2:
        chol = st.number_input("Serum Cholestoral in mg/dl")

    with col3:
        fbs = st.number_input("Fasting Blood Sugar > 120 mg/dl")

    with col1:
        restecg = st.number_input("Resting Electrocardiographic Results")

    with col2:
        thalach = st.number_input("Maximum Heart Rate Achieved")

    with col3:
        exang = st.number_input("Exercise Induced Angina")

    with col1:
        oldpeak = st.number_input("ST Depression induced by Exercise")

    with col2:
        slope = st.number_input("Slope of the peak exercise ST Segment")

    with col3:
        ca = st.number_input("Major vessels colored by Flourosopy")

    with col1:
        thal = st.number_input("thal: 0 = normal; 1 = fixed defect; 2 = reversable defect")

    # code for Prediction
    heart_diagnosis = " "

    # Creating a button for Prediction
    if st.button('Heart Disease Test Result'):
        try:
            age = int(age)
            sex = int(sex)
            cp = float(cp)
            trestbps = float(trestbps)
            chol = float(chol)
            fbs = float(fbs)
            restecg = float(restecg)
            thalach = float(thalach)
            exang = float(exang)
            oldpeak = float(oldpeak)
            slope = float(slope)
            ca = float(ca)
            thal = float(thal)
        except ValueError:
            st.error("Please provide valid numeric inputs.")
            st.stop()
            
         # Recommendations based on user inputs
        recommendations = {
            'reason': '',
            'reduce': '',
            'protect': '',
            'treatment': ''
        }

        # Perform Diabetes Prediction
        heart_prediction = heart_disease.predict([[age, sex, cp, trestbps, chol, fbs, restecg, thalach, exang, oldpeak, slope, ca, thal]])

        if heart_prediction[0] == 0:
            heart_diagnosis = "You do not have heart disease."
            if chol > 200:
               recommendations['reason'] += "Your cholesterol level is high, which is a major risk factor for heart disease. "
               recommendations['reduce'] += "You should aim to reduce cholesterol by avoiding fatty and processed foods. "
               recommendations['protect'] += "Maintain a healthy diet low in saturated fats and increase physical activity. "
               recommendations['treatment'] += "Consider cholesterol-lowering medications like statins if prescribed. "

            # Blood pressure-based recommendation
            if trestbps > 130:
               recommendations['reason'] += "Your blood pressure is elevated, increasing your risk for heart disease. "
               recommendations['reduce'] += "You should reduce salt intake, manage stress, and exercise regularly. "
               recommendations['protect'] += "Monitor blood pressure regularly and follow a heart-healthy diet. "
               recommendations['treatment'] += "Your doctor may prescribe antihypertensive medications if necessary. "

            # Age-based recommendation
            if age > 50:
               recommendations['reason'] += "Your age puts you at a higher risk for heart disease. "
               recommendations['reduce'] += "Stay physically active, eat a balanced diet, and monitor your health regularly. "
               recommendations['protect'] += "Regular checkups can help detect early signs of heart disease. "
               recommendations['treatment'] += "You may need medications or lifestyle changes to prevent heart issues. "

        else:
            heart_diagnosis = "You have heart disease."
            # Cholesterol-based recommendation
            if chol > 200:
               recommendations['reason'] += "Your cholesterol level is high, which is a major risk factor for heart disease. "
               recommendations['reduce'] += "You should aim to reduce cholesterol by avoiding fatty and processed foods. "
               recommendations['protect'] += "Maintain a healthy diet low in saturated fats and increase physical activity. "
               recommendations['treatment'] += "Consider cholesterol-lowering medications like statins if prescribed. "

            # Blood pressure-based recommendation
            if trestbps > 130:
               recommendations['reason'] += "Your blood pressure is elevated, increasing your risk for heart disease. "
               recommendations['reduce'] += "You should reduce salt intake, manage stress, and exercise regularly. "
               recommendations['protect'] += "Monitor blood pressure regularly and follow a heart-healthy diet. "
               recommendations['treatment'] += "Your doctor may prescribe antihypertensive medications if necessary. "

            # Age-based recommendation
            if age > 50:
               recommendations['reason'] += "Your age puts you at a higher risk for heart disease. "
               recommendations['reduce'] += "Stay physically active, eat a balanced diet, and monitor your health regularly. "
               recommendations['protect'] += "Regular checkups can help detect early signs of heart disease. "
               recommendations['treatment'] += "You may need medications or lifestyle changes to prevent heart issues. "

            
        # Display result
        st.success(heart_diagnosis)
        
        # Display recommendations
        st.subheader("Personalized Recommendations for Heart Disease")
        st.write("**Reason for Diagnosis:** ", recommendations['reason'])
        st.write("**How to Reduce the Risk/Impact:** ", recommendations['reduce'])
        st.write("**How to Protect from the Disease:** ", recommendations['protect'])
        st.write("**Treatment Recommendations:** ", recommendations['treatment'])

    
