import streamlit as st
import joblib
import numpy as np
from calculator import calculator_of_user
from ai import analyze_meals, extract_information_exercise
from dotenv import load_dotenv
import os


# el state para guardar datos
if "tdee" not in st.session_state:
    st.session_state.tdee = 0
if "calories_burned" not in st.session_state:
    st.session_state.calories_burned = 0
load_dotenv()
api_key = os.getenv("GROQ_API_KEY")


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
exercise_description = st.sidebar.text_area("Describe your exercise today",placeholder="e.g i ran for 30 minutes and did 20 minutes of weightlifting")

if st.sidebar.button("Calculate"):
    session_duration,workout_frequency = extract_information_exercise(exercise_description,api_key)
    gender_num = 1 if gender == "Male" else 0 

    input_data = np.array([[age,gender_num,weight,height,session_duration,workout_frequency]])

    calories_burned = model.predict(input_data)[0]
    bmr = calculator_of_user(weight,height * 100, age, gender,)
    tdee = bmr * 1.55
    #state session
    st.session_state.tdee = tdee
    st.session_state.calories_burned = calories_burned


    st.metric("Calories Burned",f"{calories_burned:.0f} kcal")
    
    col1, col2, col3 = st.columns(3)
    col1.metric("Calories Burned (Exercise)", f"{calories_burned:.0f} Kcal")
    col2.metric("BMR (Basal Metabolic Rate)", f"{bmr:.0f} Kcal")
    col3.metric("TDEE (Total Daily Energy Expenditure)",f"{tdee:.0f} kcal")





#calcular con ia
st.subheader("🍽️ What did you eat today?")
meals = st.text_area("Describe your meals (e.g. 2 eggs, 1 cup of oatmeal, chicken breast with rice)")
if st.button("Analyze my meals"):
    if meals:
        with st.spinner("Analyzing your meals..."):
                analysis = analyze_meals(meals,st.session_state.tdee,api_key,st.session_state.calories_burned,)
                st.subheader("🧠 Nutritionist AI Analysis")
                st.write(analysis)

    else:
            st.warning("please describe what u ate today")
      
    



