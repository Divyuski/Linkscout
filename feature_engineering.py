
import pandas as pd
from detector import extract_url_features
from sklearn.ensemble import RandomForestClassifier
import joblib

# Load our dataset
data = pd.read_csv("phishing_url_dataset_unique.csv")

# Extract features from every URL
feature_rows = data["url"].apply(extract_url_features)

# Convert extracted features into a DataFrame
features = pd.DataFrame(feature_rows.tolist())

# Add the original labels
processed_data = pd.concat(
    [features, data["label"]],
    axis=1
)

# Display the result
print(processed_data.head())

print("\nDataset shape:")
print(processed_data.shape)

# Separate input features and target label

X = processed_data.drop("label", axis=1)

y = processed_data["label"]

from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("\nTraining Features:", X_train.shape)
print("Testing Features:", X_test.shape)

print("Training Labels:", y_train.shape)
print("Testing Labels:", y_test.shape)

# Create the Machine Learning model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

# Train the model
model.fit(X_train, y_train)

print("\nModel Training Completed!")

# Make predictions using testing data
y_pred = model.predict(X_test)

print("\nPredictions:")
print(y_pred[:10])

print("\nActual Labels:")
print(y_test[:10].values)

from sklearn.metrics import accuracy_score

accuracy = accuracy_score(y_test, y_pred)

print("\nModel Accuracy:")
print(accuracy * 100, "%")

from sklearn.metrics import confusion_matrix

cm = confusion_matrix(y_test, y_pred)

print("\nConfusion Matrix:")
print(cm)

from sklearn.metrics import classification_report

print("\nClassification Report:")
print(classification_report(y_test, y_pred))

# Save the trained model
joblib.dump(model, "phishing_model.pkl")

print("\nModel Saved Successfully!")