import streamlit as st
import pickle
import numpy as np

# Load the trained model
with open("model_pickle", "rb") as file:
    model = pickle.load(file)

# Title
st.title("🌧️ Rainfall Prediction")
st.write("Enter the weather details below.")

# Input fields
year = st.number_input("Year", min_value=1900, max_value=2100, value=2024)
month = st.number_input("Month", min_value=1, max_value=12, value=1)
day = st.number_input("Day", min_value=1, max_value=31, value=1)

specific_humidity = st.number_input(
    "Specific Humidity",
    value=8.73,
    format="%.2f"
)

relative_humidity = st.number_input(
    "Relative Humidity",
    value=50.81,
    format="%.2f"
)

temperature = st.number_input(
    "Temperature (°C)",
    value=25.83,
    format="%.2f"
)

# Prediction
if st.button("Predict Rainfall"):
    input_data = np.array([[year,
                            month,
                            day,
                            specific_humidity,
                            relative_humidity,
                            temperature]])

    prediction = model.predict(input_data)

    st.success(f"Predicted Rainfall: {prediction[0]:.2f}")
