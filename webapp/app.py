import requests
from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    resp = requests.get('http://api:5001/data')
    return f"<h1>Web App</h1><p>{resp.json()}</p>"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
