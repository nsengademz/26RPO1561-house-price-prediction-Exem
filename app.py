import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

# The model file must be in the same folder as this app.py file.
MODEL_PATH = Path(__file__).parent / "house_price_model.sav"

st.set_page_config(
    page_title="House Price Prediction",
    page_icon="🏠",
    layout="centered"
)

st.title("🏠 House Price Prediction System")
st.write(
    "Estimate a house price in Million RWF using the trained "
    "Multiple Linear Regression model."
)

@st.cache_resource
def load_model(path):
    return joblib.load(path)

if not MODEL_PATH.exists():
    st.error(
        "The model file 'house_price_model.sav' was not found. "
        "Upload it to the same GitHub repository folder as app.py."
    )
    st.stop()

try:
    model = load_model(MODEL_PATH)
except Exception as exc:
    st.error(f"Could not load the model file: {exc}")
    st.stop()

st.header("Enter House Details")

col1, col2 = st.columns(2)

with col1:
    area = st.number_input("Area (m²)", min_value=1.0, value=120.0, step=1.0)
    bedrooms = st.number_input("Bedrooms", min_value=0, value=3, step=1)
    bathrooms = st.number_input("Bathrooms", min_value=0, value=2, step=1)

with col2:
    house_age = st.number_input("House Age (years)", min_value=0, value=5, step=1)
    distance = st.number_input(
        "Distance to City (km)", min_value=0.0, value=5.0, step=0.5
    )
    parking = st.number_input("Parking Spaces", min_value=0, value=1, step=1)

neighborhood = st.selectbox(
    "Neighborhood",
    ["Gasabo", "Huye", "Kicukiro", "Kigali City", "Musanze", "Nyarugenge"]
)

if st.button("Predict House Price", type="primary"):
    # Column names and order must match the model training data in Part B.
    input_data = pd.DataFrame([{
        "Area_m2": area,
        "Bedrooms": bedrooms,
        "Bathrooms": bathrooms,
        "House_Age_Years": house_age,
        "Distance_to_City_km": distance,
        "Parking_Spaces": parking,
        "Neighborhood": neighborhood
    }])

    try:
        predicted_price = float(model.predict(input_data)[0])
        st.subheader("Estimated House Price")
        st.success(f"{predicted_price:,.2f} Million RWF")
        st.caption(
            "This is a model-based estimate, not a formal property valuation. "
            "Actual market prices may differ."
        )
    except Exception as exc:
        st.error(f"Prediction failed: {exc}")
        st.info(
            "Check that the saved model was trained using the same seven "
            "input columns shown in this application."
        )

st.divider()
st.caption("Machine Learning Assignment — Multiple Linear Regression")
