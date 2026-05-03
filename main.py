from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return '<h1>UQU Cloud Computing Assignment 2</h1><p>PaaS Project successfully deployed on the cloud!</p>'

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)