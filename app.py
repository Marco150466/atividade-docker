from flask import Flask
app = Flask(__name__)

@app.route('/')
def hello():
    return "Olá! Este código Python está rodando dentro de um Container Docker!"

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)