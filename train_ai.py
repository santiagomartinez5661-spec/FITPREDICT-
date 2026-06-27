import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error
import joblib

#DATA SET CHAFA JAJA
#df = pd.read_csv("exercise_dataset.csv")
#print(df.head())
#print(df.columns)

df = pd.read_csv("gym_members_exercise_tracking.csv")
#print(df.head())
#print(df.columns)
features = ["Age","Gender","Weight (kg)","Height (m)","Session_Duration (hours)","Workout_Frequency (days/week)"]
target = "Calories_Burned"
df["Gender"] = df["Gender"].map({"Male": 0,"Female":1})
X = df[features]
Y = df[target]
X_train, X_test, Y_train, Y_test, = train_test_split(X, Y, test_size= 0.3, random_state= 42)
# estimator son cuantos arboles va a usar, y states es para que siempre use los mismos datos
model = RandomForestRegressor(n_estimators=700,random_state=42)
# es para que agarre el 70/30
model.fit(X_train, Y_train)
predictions = model.predict(X_test)
#comparacion de predicciones y datos reales
error = mean_absolute_error(Y_test,predictions)
#te saca a cuantas calorias se equivoca el modelo
print(f"mean absolute error : {error:.2f} calories")
joblib.dump(model,"fitness_model.pkl")
print("MODEL SAVED!!")