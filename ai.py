from groq import Groq

def analyze_meals(meals,tdee,api_key,calories_burned):
    calories_burned = float(calories_burned)
    tdee = float(tdee)
    client = Groq(api_key=api_key)
    response = client.chat.completions.create(
        model = 'llama-3.3-70b-versatile',
        messages= [
            {
                "role" : "system",
                "content" : "You are a professional nutritionist. Analyze the user's meals, calculate total calories consumed, and tell them if they are in a caloric deficit or surplus based on their TDEE. Be clear and concise. Respond in English."
            },
            {
                "role" : "user",
                "content" : f"""My TDEE is {tdee:.0f} calories.
                today i burned {calories_burned:.0f} calories through exercise.
                today i ate:{meals}
                

                please:
                1. estimate the calories of each food I mentioned
                2. calculate my total calories consumed 
                3. consider my exercise calories burned
                4. Tell me if I am in deficit or surplus and by how many calories
                5. give me a brief recomendation"""

            }
        ]
    )
    return response.choices [0].message.content

#extraer la informacion 
def extract_information_exercise(exercise_description,api_key):
    client = Groq(api_key=api_key)
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages= [
            {
                "role" : "system",
                "content" : "You are a fitness expert. Extract exercise data from the user's description and respond ONLY with a JSON object with these exact keys: session_duration (in hours, as a float) and workout_frequency (days per week, as an integer). No explanation, just the JSON."
            },
            {
                "role" :  "user",
                "content" : f"Extract the exercise data from this: {exercise_description}"
            }
        ]
    )
    import json 
    data = json.loads(response.choices[0].message.content)
    return data["session_duration"],data["workout_frequency"]