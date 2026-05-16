import pandas as pd
import numpy as np
import pickle
import streamlit as st
from streamlit_option_menu import option_menu


lung_cancer = pickle.load(open("F:\\multiple_disease_prediction-master\\notebook_files\\lung_cancer_model.sav", "rb"))

# sidebar for navigation

with st.sidebar:
    selected = option_menu("Multiple Disease Prediction System using Machine Learning",

                           ["Diabetes Prediction",
                            "Heart Disese Prediction",
                            "Lung Cancer Prediction"],

                           icons=["activity", "heart-fill","apple"],

                           default_index=0)

 #Lung Cancer Prediction Page:

if (selected == "Lung Cancer Prediction"):

    # page title
    st.title("Lung Cancer Prediction using Machine Learning")

    # getting the input data from the user
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        GENDER = st.number_input("GENDER")

    with col2:
        AGE = st.number_input("AGE")

    with col3:
        SMOKING = st.number_input("SMOKING")

    with col4:
        YELLOW_FINGERS = st.number_input("YELLOW_FINGERS")

    with col1:
        ANXIETY = st.number_input("ANXIETY")

    with col2:
        PEER_PRESSURE = st.number_input("PEER_PRESSURE")

    with col3:
        CHRONIC_DISEASE = st.number_input("CHRONIC DISEASE")

    with col4:
        FATIGUE = st.number_input("FATIGUE")

    with col1:
        ALLERGY = st.number_input("ALLERGY")

    with col2:
        WHEEZING = st.number_input("WHEEZING")

    with col3:
        ALCOHOL_CONSUMING = st.number_input("ALCOHOL CONSUMING")

    with col4:
        COUGHING = st.number_input("COUGHING")

    with col1:
        SHORTNESS_OF_BREATH = st.number_input("SHORTNESS OF BREATH")

    with col2:
        SWALLOWING_DIFFICULTY = st.number_input("SWALLOWING DIFFICULTY")
    
    with col3:
        CHEST_PAIN = st.number_input("CHEST PAIN")
    

    # code for Prediction
    lung_cancer_result = " "


    # Code for Prediction
    lung_cancer_diagnosis = " "

    # Creating a button for Prediction
    if st.button('Lung Cancer Test Result'):
        try:
           GENDER = int(GENDER)
           AGE = int(AGE)
           SMOKING = int(SMOKING)
           YELLOW_FINGERS = int(YELLOW_FINGERS)
           ANXIETY = int(ANXIETY)
           PEER_PRESSURE = int(PEER_PRESSURE)
           CHRONIC_DISEASE = int(CHRONIC_DISEASE)
           FATIGUE = int(FATIGUE)
           ALLERGY = int(ALLERGY)
           WHEEZING = int(WHEEZING)
           ALCOHOL_CONSUMING = int(ALCOHOL_CONSUMING)
           COUGHING = int(COUGHING)
           SHORTNESS_OF_BREATH = int(SHORTNESS_OF_BREATH)
           SWALLOWING_DIFFICULTY = int(SWALLOWING_DIFFICULTY)
           CHEST_PAIN=int(CHEST_PAIN)
        except ValueError:
           st.error("Please enter valid numeric values.")
           st.stop()  # Stop execution if input is invalid
        
        except Exception as e:
           st.error(f"An error occurred: {e}")
            
        # Recommendations based on user inputs
        recommendations = {
            'reason': '',
            'reduce': '',
            'protect': '',
            'treatment': ''
        }

        lung_cancer_prediction = lung_cancer.predict([[SMOKING, YELLOW_FINGERS, ANXIETY, PEER_PRESSURE, 
                                                        CHRONIC_DISEASE, FATIGUE, ALLERGY, WHEEZING, ALCOHOL_CONSUMING, 
                                                        COUGHING, SHORTNESS_OF_BREATH, SWALLOWING_DIFFICULTY, CHEST_PAIN]])

        if lung_cancer_prediction[0] == 0:
            lung_cancer_diagnosis = "You do not have lung cancer."
            # Smoking-based recommendation
            if SMOKING == 1:
               recommendations['reason'] += "Smoking is a major cause of lung cancer. "
               recommendations['reduce'] += "Stop smoking immediately. Seek help through cessation programs or nicotine replacement therapy. "
               recommendations['protect'] += "Avoid exposure to secondhand smoke and toxic chemicals. "
               recommendations['treatment'] += "Consider lung screening and discuss treatment options like surgery, radiation, or chemotherapy. "

            # Age-based recommendation
            if AGE > 50:
               recommendations['reason'] += "Your age increases the risk of lung cancer. "
               recommendations['reduce'] += "Get regular check-ups and screenings for early detection. "
               recommendations['protect'] += "Maintain a healthy lifestyle with a focus on lung health. "
               recommendations['treatment'] += "Consult with your doctor about early detection tests like low-dose CT scans. "

            # Coughing and Shortness of Breath recommendations
            if COUGHING == 1 or SHORTNESS_OF_BREATH == 1:
                recommendations['reason'] += "Persistent coughing and shortness of breath can indicate lung problems. "
                recommendations['reduce'] += "Monitor symptoms and seek medical advice if they "

        else:
            lung_cancer_diagnosis = "You have lung cancer."
           # Smoking-based recommendation
            if SMOKING == 1:
                recommendations['reason'] += "Smoking is a major cause of lung cancer. "
                recommendations['reduce'] += "Stop smoking immediately. Seek help through cessation programs or nicotine replacement therapy. "
                recommendations['protect'] += "Avoid exposure to secondhand smoke and toxic chemicals. "
                recommendations['treatment'] += "Consider lung screening and discuss treatment options like surgery, radiation, or chemotherapy. "

            # Age-based recommendation
            if AGE > 50:
               recommendations['reason'] += "Your age increases the risk of lung cancer. "
               recommendations['reduce'] += "Get regular check-ups and screenings for early detection. "
               recommendations['protect'] += "Maintain a healthy lifestyle with a focus on lung health. "
               recommendations['treatment'] += "Consult with your doctor about early detection tests like low-dose CT scans. "

            # Coughing and Shortness of Breath recommendations
            if COUGHING == 1 or SHORTNESS_OF_BREATH == 1:
                recommendations['reason'] += "Persistent coughing and shortness of breath can indicate lung problems. "
                recommendations['reduce'] += "Monitor symptoms and seek medical advice if they "
    
        # Display result
        st.success(lung_cancer_diagnosis)
    
    
    
        st.subheader("Personalized Recommendations for Lung Cancer")
        st.write("**Reason for Diagnosis:** ", recommendations['reason'])
        st.write("**How to Reduce the Risk/Impact:** ", recommendations['reduce'])
        st.write("**How to Protect from the Disease:** ", recommendations['protect'])
        st.write("**Treatment Recommendations:** ", recommendations['treatment'])

    