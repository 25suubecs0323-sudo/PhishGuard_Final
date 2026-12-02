# PhishGuard AI Web Application

## 1. Export the trained model from Google Colab
Run the notebook cells that train and save the model. Then run:

```python
from google.colab import files
files.download("phishguard_model.pkl")
files.download("phishguard_features.pkl")
```

## 2. Put the files in this project folder
Copy both downloaded `.pkl` files into the same folder as `app.py`.

Your folder should look like this:

```text
phishguard_web_app/
  app.py
  requirements.txt
  phishguard_model.pkl
  phishguard_features.pkl
  templates/
    index.html
```

## 3. Install and run (Windows)
Open Command Prompt in this folder and run:

```bash
py -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Open the local address shown in the terminal (normally http://127.0.0.1:5000).

## Important
The label mapping in this app follows the supplied notebook: label 0 is treated as phishing and label 1 as legitimate. The confidence shown is the model's probability estimate, not proof that a website is safe. Do not use this demo as the only security check.

## Online deployment on Render
Create a GitHub repository and upload all project files plus both .pkl model files. Then create a Render Web Service connected to that repository.
Build command: pip install -r requirements.txt
Start command: gunicorn app:app
