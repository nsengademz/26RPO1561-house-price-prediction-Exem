# House Price Prediction Using Multiple Linear Regression

## Project description
This project uses a trained Multiple Linear Regression model to estimate house
prices in Million RWF. The model uses the house's area, bedrooms, bathrooms,
age, distance to the city, parking spaces, and neighborhood.

## Project files
```text
House_Price_Prediction/
├── app.py
├── house_price_model.sav
├── README.md
└── requirements.txt
```

## Requirements
Python 3.9 or later is recommended. Install the packages with:

```bash
pip install -r requirements.txt
```

## Run locally
Make sure `app.py` and `house_price_model.sav` are in the same folder. Open a
terminal in that folder and run:

```bash
streamlit run app.py
```

Streamlit will show a local web address, usually http://localhost:8501.

## Use the application
1. Enter the house area, bedrooms, bathrooms, age, distance to the city, and
   parking spaces.
2. Select the neighborhood.
3. Click **Predict House Price**.
4. Read the estimated price in Million RWF.

## Model information
The application loads `house_price_model.sav`, which should be the complete
trained scikit-learn pipeline saved in Part D. The pipeline must include the
same preprocessing and feature columns used when training the model.

## Evaluation
The model was evaluated in the notebook using R², Adjusted R², Mean Absolute
Error (MAE), and Root Mean Squared Error (RMSE). Add your actual metric values
to this section after copying them from Part C.

## Disclaimer
Predictions are estimates from a machine learning model and are not formal
property valuations. Actual selling prices may differ.

## Author
Machine Learning Assignment — House Price Prediction.
