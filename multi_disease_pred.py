# -*- coding: utf-8 -*-
import pickle
import streamlit as st
from streamlit_option_menu import option_menu

diabetes_model = pickle.load(open('C:/Users/shrut/OneDrive/Desktop/Multiple_Disease_prediction_system/models/Diabetes_prediction_model.sav', 'rb'))
heart_disease_model = pickle.load(open('C:/Users/shrut/OneDrive/Desktop/Multiple_Disease_prediction_system/models/heart_disease.sav', 'rb'))
parkinsons_model = pickle.load(open('C:/Users/shrut/OneDrive/Desktop/Multiple_Disease_prediction_system/models/Parkinsons_model.sav', 'rb'))

with st.sidebar:
    selected = option_menu('Multiple Disease Prediction System',
                           ['Diabetes Prediction', 'Heart Disease Prediction', 'Parkinsons Prediction'],
                           icons=['activity', 'heart', 'person'],
                           default_index=0)

if selected == 'Diabetes Prediction':
    st.title('Diabetes Prediction using Machine Learning')
    col1, col2, col3 = st.columns(3)
    with col1:
        Pregnancies = st.number_input('Number of Pregnancies', min_value=0, max_value=20, value=0)
    with col2:
        Glucose = st.number_input('Glucose Level', min_value=0, max_value=300, value=0)
    with col3:
        BloodPressure = st.number_input('Blood Pressure Value', min_value=0, max_value=200, value=0)
    with col1:
        SkinThickness = st.number_input('Skin Thickness value', min_value=0, max_value=100, value=0)
    with col2:
        Insulin = st.number_input('Insulin Level', min_value=0, max_value=1000, value=0)
    with col3:
        BMI = st.number_input('BMI value', min_value=0.0, max_value=100.0, value=0.0)
    with col1:
        DiabetesPedigreeFunction = st.number_input('Diabetes Pedigree Function Value', min_value=0.0, max_value=3.0, value=0.0)
    with col2:
        Age = st.number_input('Age of the Person', min_value=0, max_value=120, value=0)
    diab_diagnosis = ''
    if st.button('Diabetes Test Result'):
        diab_prediction = diabetes_model.predict([[
            int(Pregnancies), int(Glucose), int(BloodPressure), int(SkinThickness),
            int(Insulin), float(BMI), float(DiabetesPedigreeFunction), int(Age)
        ]])
        if diab_prediction[0] == 1:
            diab_diagnosis = 'The person is Diabetic'
        else:
            diab_diagnosis = 'The person is not Diabetic'
    st.success(diab_diagnosis)

if selected == 'Heart Disease Prediction':
    st.title('Heart Disease Prediction Using ML')
    col1, col2, col3 = st.columns(3)
    with col1:
        age = st.number_input('Age of the Person', min_value=0, max_value=120, value=0)
    with col2:
        sex = st.selectbox('Sex(1=Male,0=Female)', [0, 1])
    with col3:
        cp = st.number_input('Chest Pain Type (0–3)', min_value=0, max_value=3, value=0)
    with col1:
        trestbps = st.number_input('Resting Blood Pressure (mm Hg)', min_value=0, max_value=300, value=0)
    with col2:
        chol = st.number_input('Serum Cholestoral (mg/dl)', min_value=0, max_value=600, value=0)
    with col3:
        fbs = st.selectbox('Fasting Blood Sugar > 120 mg/dl(1=Yes,0=No)', [0, 1])
    with col1:
        restecg = st.number_input('Resting ECG Results (0–2)', min_value=0, max_value=2, value=0)
    with col2:
        thalach = st.number_input('Maximum Heart Rate Achieved', min_value=0, max_value=300, value=0)
    with col3:
        exang = st.selectbox('Exercise Induced Angina(1=Yes,0=No)', [0, 1])
    with col1:
        oldpeak = st.number_input('ST Depression Induced by Exercise', min_value=0.0, max_value=10.0, value=0.0)
    with col2:
        slope = st.number_input('Slope of Peak Exercise ST Segment (0–2)', min_value=0, max_value=2, value=0)
    with col3:
        ca = st.number_input('Number of Major Vessels Colored by Fluoroscopy (0–3)', min_value=0, max_value=3, value=0)
    with col1:
        thal = st.number_input('Thalassemia (1 = Normal, 2 = Fixed Defect, 3 = Reversible Defect)', min_value=1, max_value=3, value=1)
    heart_diagnosis = ''
    if st.button('Heart Disease Test Result'):
        heart_prediction = heart_disease_model.predict([[
            int(age), int(sex), int(cp), int(trestbps), int(chol), int(fbs),
            int(restecg), int(thalach), int(exang), float(oldpeak),
            int(slope), int(ca), int(thal)
        ]])
        if heart_prediction[0] == 1:
            heart_diagnosis = 'The Person has Heart Disease'
        else:
            heart_diagnosis = 'The Person does not have Heart Disease'
    st.success(heart_diagnosis)

if selected == 'Parkinsons Prediction':
    st.title("Parkinson's Disease Prediction using ML")
    col1, col2, col3, col4, col5 = st.columns(5)
    with col1:
        fo = st.number_input('MDVP:Fo(Hz)')
    with col2:
        fhi = st.number_input('MDVP:Fhi(Hz)')
    with col3:
        flo = st.number_input('MDVP:Flo(Hz)')
    with col4:
        Jitter_percent = st.number_input('MDVP:Jitter(%)')
    with col5:
        Jitter_abs = st.number_input('MDVP:Jitter(Abs)')
    with col1:
        RAP = st.number_input('MDVP:RAP')
    with col2:
        PPQ = st.number_input('MDVP:PPQ')
    with col3:
        DDP = st.number_input('Jitter:DDP')
    with col4:
        Shimmer = st.number_input('MDVP:Shimmer')
    with col5:
        Shimmer_dB = st.number_input('MDVP:Shimmer(dB)')
    with col1:
        APQ3 = st.number_input('Shimmer:APQ3')
    with col2:
        APQ5 = st.number_input('Shimmer:APQ5')
    with col3:
        APQ = st.number_input('MDVP:APQ')
    with col4:
        DDA = st.number_input('Shimmer:DDA')
    with col5:
        NHR = st.number_input('NHR')
    with col1:
        HNR = st.number_input('HNR')
    with col2:
        RPDE = st.number_input('RPDE')
    with col3:
        DFA = st.number_input('DFA')
    with col4:
        spread1 = st.number_input('spread1')
    with col5:
        spread2 = st.number_input('spread2')
    with col1:
        D2 = st.number_input('D2')
    with col2:
        PPE = st.number_input('PPE')
    parkinsons_diagnosis = ''
    if st.button("Parkinson's Test Result"):
        parkinsons_prediction = parkinsons_model.predict([[
            float(fo), float(fhi), float(flo), float(Jitter_percent), float(Jitter_abs),
            float(RAP), float(PPQ), float(DDP), float(Shimmer), float(Shimmer_dB),
            float(APQ3), float(APQ5), float(APQ), float(DDA), float(NHR), float(HNR),
            float(RPDE), float(DFA), float(spread1), float(spread2), float(D2), float(PPE)
        ]])
        if parkinsons_prediction[0] == 1:
            parkinsons_diagnosis = "The person has Parkinson's Disease"
        else:
            parkinsons_diagnosis = "The person does not have Parkinson's Disease"
    st.success(parkinsons_diagnosis)
