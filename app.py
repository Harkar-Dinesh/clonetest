from flask import Flask,numpy,pandas

app = Flask(__name__)

@app.route('/')
def home():
    return "Hello World! Welcome to my Python Application"

if __name__ == '__main__':
   app.run(host='0.0.0.0', port=7000)
