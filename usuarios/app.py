from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return "Servicio USUARIOS funcionando"

@app.route("/usuarios")
def usuarios():
    return jsonify([
        {"id": 1, "nombre": "Juan"},
        {"id": 2, "nombre": "Maria"}
    ])

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
