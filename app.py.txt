
import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

st.set_page_config(page_title="House Price Prediction", page_icon="🏠")

st.title("House Price Prediction System")
st.write("Estimate house prices in Million RWF.")

MODEL_PATH = Path(__file__).parent / "house_price_model.sav"

@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)

if not MODEL_PATH.exists():
    st.error("Model file not found.")
    st.stop()

model = load_model()

st.header("Enter House Details")

area = st.number_input("Area (m²)", min_value=1.0, value=120.0)
bedrooms = st.number_input("Bedrooms", min_value=0, value=3)
bathrooms = st.number_input("Bathrooms", min_value=0, value=2)
age = st.number_input("House Age (years)", min_value=0, value=5)
distance = st.number_input("Distance to City (km)", min_value=0.0, value=5.0)
parking = st.number_input("Parking Spaces", min_value=0, value=1)

neighborhood = st.selectbox(
    "Neighborhood",
    ["Gasabo", "Huye", "Kicukiro", "Kigali City", "Musanze", "Nyarugenge"]
)

if st.button("Predict House Price"):
    data = pd.DataFrame([{
        "Area_m2": area,
        "Bedrooms": bedrooms,
        "Bathrooms": bathrooms,
        "House_Age_Years": age,
        "Distance_to_City_km": distance,
        "Parking_Spaces": parking,
        "Neighborhood": neighborhood
    }])

    prediction = model.predict(data)[0]
    st.success(f"Estimated Price: {prediction:,.2f} Million RWF")
