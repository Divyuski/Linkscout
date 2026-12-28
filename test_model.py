import joblib

model = joblib.load("phishing_model.pkl")

print("Model Loaded Successfully!")
print(model)