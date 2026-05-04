from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import joblib

app = FastAPI()

# Enable CORS so the Chrome Extension can talk to localhost
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Allow all origins for development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load the trained model
try:
    model = joblib.load('phishing_model.pkl')
except FileNotFoundError:
    print("Error: Run train_model.py first to generate the model.")

class URLRequest(BaseModel):
    url: str

# Must match the extraction logic used during training EXACTLY
def extract_features(url):
    return [
        len(url),
        url.count('.'),
        url.count('@'),
        url.count('-'),
        1 if 'https' in url else 0,
        1 if '//' in url[7:] else 0
    ]

@app.post("/predict")
async def predict_url(request: URLRequest):
    features = extract_features(request.url)
    # Model expects a 2D array, so we wrap features in a list
    prediction = model.predict([features])[0] 
    
    status = "phishing" if prediction == 1 else "safe"
    return {"url": request.url, "status": status}