from flask import Flask, render_template, request
import joblib
import pandas as pd
import re
import ipaddress
from urllib.parse import urlparse

app = Flask(__name__)

# Keep these two files in the same folder as app.py.
model = joblib.load("phishguard_model.pkl")
feature_columns = joblib.load("phishguard_features.pkl")

def extract_features(url):
    url = str(url).strip()
    if not re.match(r"^https?://", url, re.I):
        url = "http://" + url

    parsed = urlparse(url)
    hostname = parsed.netloc.lower()

    try:
        ipaddress.ip_address(hostname.split(":")[0])
        has_ip = 1
    except ValueError:
        has_ip = 0

    return {
        "url_length": len(url),
        "hostname_length": len(hostname),
        "path_length": len(parsed.path),
        "dot_count": url.count("."),
        "hyphen_count": url.count("-"),
        "at_count": url.count("@"),
        "question_count": url.count("?"),
        "equal_count": url.count("="),
        "https": int(parsed.scheme == "https"),
        "digit_count": sum(c.isdigit() for c in url),
        "has_ip": has_ip,
        "subdomain_count": max(0, hostname.split(":")[0].count(".") - 1)
    }

@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    entered_url = ""
    confidence = None
    error = None

    if request.method == "POST":
        entered_url = request.form.get("url", "").strip()

        if not entered_url:
            error = "Please enter a website URL."
        else:
            try:
                features = extract_features(entered_url)
                input_data = pd.DataFrame([features])[feature_columns]
                prediction = int(model.predict(input_data)[0])
                probabilities = model.predict_proba(input_data)[0]
                confidence = round(float(max(probabilities)) * 100, 2)

                # This follows the label mapping used in the supplied notebook:
                # 0 = phishing, 1 = legitimate.
                result = "phishing" if prediction == 0 else "safe"
            except Exception:
                error = "The URL could not be scanned. Please check it and try again."

    return render_template(
        "index.html",
        result=result,
        entered_url=entered_url,
        confidence=confidence,
        error=error
    )

if __name__ == "__main__":
    app.run(debug=True)
