import pickle
from flask import Flask, render_template, request
from feature_engineering import extract_features

app = Flask(__name__)

# Load the trained Random Forest brain artifact we compiled
print("[*] Loading trained machine learning weights from model.pkl...")
with open("model.pkl", "rb") as f:
    model = pickle.load(f)
print("[+] Brain artifact successfully loaded. Engine online.")

@app.route("/", methods=["GET", "POST"])
def index():
    prediction = ""
    target_url = ""
    features_preview = None
    
    if request.method == "POST":
        target_url = request.form.get("url", "")
        if target_url:
            # 1. Extract raw forensic features from the live input URL
            features = extract_features(target_url)
            features_preview = features.copy() # Capture features for UI preview
            
            # 2. Extract values in the exact array format the model expects
            feature_vector = [list(features.values())]
            
            # 3. Predict class (0 = Safe, 1 = Threat)
            result = model.predict(feature_vector)[0]
            
            if result == 1:
                prediction = "⚠️ THREAT DETECTED: Malicious Phishing Infrastructure"
            else:
                prediction = "✅ SAFE: Legitimate Domain Path Structure"
                
    return render_template("index.html", 
                           prediction=prediction, 
                           url=target_url, 
                           features=features_preview)

if __name__ == "__main__":
    # Start the local deployment web server
    app.run(host="127.0.0.1", port=5000, debug=True)
