from flask import Flask, jsonify

app = Flask(__name__)

productos = [
    {"id": 1, "nombre": "Arroz", "precio": 2500},
    {"id": 2, "nombre": "Azúcar", "precio": 3000}
]

@app.route("/")
def home():
    return "PRODUCTOS funcionando"

@app.route("/productos")
def get_productos():
    return jsonify(productos)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5002)


