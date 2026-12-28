import joblib
import pandas as pd
from detector import extract_url_features

# Load the trained ML model
model = joblib.load("phishing_model.pkl")


def predict_url(url):

    # Extract URL features
    features = extract_url_features(url)

    # Convert features into a DataFrame
    input_data = pd.DataFrame([features])

    # Make prediction
    prediction = model.predict(input_data)[0]

    if prediction == 1:
        result = "Phishing"
    else:
        result = "Legitimate"

    return result

print("\nTesting ML Detector:")

print(predict_url("https://example.com"))

print(predict_url("https://google.com"))