pip install -r requirements.txt
$env:API_KEY = "MY_SECRET_123"        (run in same terminal)
Invoke-RestMethod http://127.0.0.1:5000/predict
Invoke-RestMethod -Uri "http://127.0.0.1:5000/predict?temperature=42" -Headers @{"x-api-key"="MY_SECRET_123"}