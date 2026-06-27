import streamlit as st
import joblib
import numpy as np
from calculator import calculator_of_user

st.set_page_config(
    page_title= "FitPredict",
    page_icon= "🏋️",
    layout= "wide"
)

st.title("Fitpredict")
st.markdown("### Your AI-powered fitness & calorie analyzer")
#cargar modelo
model = joblib.load("fitness_model.pkl")
# el usuario ingresa sus datos
st.sidebar.header("Enter Your Data")

age = st.sidebar.number_input("Age",min_value= 10 , max_value= 100, value= 25)
gender = st.sidebar.selectbox("Gemder",["Male","Female"])
weight = st.sidebar.number_input("weight (kg)", min_value= 30.0, max_value= 300.0, value= 70.0)
height = st.sidebar.number_input("height (m)", min_value= 1.0, max_value= 2.5, value= 1.70)
session_duration = st.sidebar.number_input("Session Duration (hours)", min_value= 0.1, max_value= 5.0, value= 1.0)
workout_frequency = st.sidebar.number_input("Workout Frequency (days/week)", min_value=1, max_value=7, value= 3)

if st.sidebar.button("Calculate"):
    gender_num = 1 if gender == "male" else 0 

    input_data = np.array([[age,gender_num,weight,height,session_duration,workout_frequency]])

    calories_burned = model.predict(input_data)[0]
    bmr = calculator_of_user(weight,height * 100, age, gender,)
    tdee = bmr * 1.55


    st.metric("Calories Burned",f"{calories_burned:.0f} kcal")
    
    col1, col2, col3 = st.columns(3)
    col1.metric("Calories Burned (Exercise)", f"{calories_burned:.0f} Kcal")
    col2.metric("BMR (Basal Metabolic Rate)", f"{bmr:.0f} Kcal")
    col3.metric("TDEE (Total Daily Energy Expenditure)",f"{tdee:.0f} kcal")



