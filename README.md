
# Linkscout – ML-Based Phishing URL Detection System

## About the Project
Linkscout is a machine learning-based URL detection system designed to identify potentially suspicious and phishing links.

It uses a Random Forest classification model to analyse URL characteristics and predict whether a URL is potentially phishing or legitimate.

## Features
- Machine Learning-based URL classification
- URL feature extraction
- Interactive Streamlit dashboard
- Chrome browser extension
- Automatic warning for potentially phishing links
- Scan history

## Technologies Used
- Python
- Streamlit
- Flask
- JavaScript
- HTML
- CSS
- Pandas
- Scikit-learn
- Random Forest
- Joblib

## Machine Learning
The project uses a Random Forest classifier trained on URL-based features, including:
- URL length
- Domain length
- Dot count
- Subdomain count
- HTTPS usage
- IP address detection
- @ symbol detection
- Punycode detection
- Suspicious keyword detection

## Project Structure
- app.py – Streamlit dashboard
- api.py – Flask API
- detector.py – URL feature extraction
- ml_detector.py – ML prediction
- phishing_model.pkl – Trained model
- extension/ – Chrome extension files

## How to Run

### 1. Install dependencies
pip install streamlit flask flask-cors pandas scikit-learn joblib

### 2. Run the web application
py -m streamlit run app.py

### 3. Run the API
py api.py

### 4. Load Chrome Extension
- Open chrome://extensions
- Enable Developer Mode
- Click Load Unpacked
- Select the extension folder

## Model Evaluation
The Random Forest model achieved approximately 99.92% accuracy on the held-out test split of the selected dataset.

Note: This result is dataset-specific and does not guarantee real-world detection accuracy.

## Disclaimer
Linkscout is an educational cybersecurity prototype. Its predictions are not a guarantee that a website is safe or malicious.
