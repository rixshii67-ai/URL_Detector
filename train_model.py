import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib
import re

# 1. Define the Feature Extraction Function
def extract_features(url):
    features = [
        len(url),                      # Length of URL
        url.count('.'),                # Number of dots
        url.count('@'),                # Presence of @ symbol
        url.count('-'),                # Number of hyphens
        1 if 'https' in url else 0,    # Uses HTTPS
        1 if '//' in url[7:] else 0    # Double slash redirection
    ]
    return features

# 2. Prepare Dummy Data (Replace this with pd.read_csv('your_dataset.csv'))
# Format: [URL, Label (0=Safe, 1=Phishing)]
data = [
    ("https://www.google.com", 0),
    ("http://secure-login-paypal-update.com/login", 1),
    ("https://github.com", 0),
    ("http://www.free-iphone-winner.com@192.168.1.1/claim", 1)
]

# Extract features for training
X = [extract_features(item[0]) for item in data]
y = [item[1] for item in data]

# 3. Train the Model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X, y)

# 4. Save the Model
joblib.dump(model, 'phishing_model.pkl')
print("Model trained and saved as 'phishing_model.pkl'")