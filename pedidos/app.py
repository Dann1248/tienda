from flask import Flask, jsonify
import requests

app = Flask(__name__)

@app.route("/")
def home():
    return "PEDIDOS funcionando"

@app.route("/pedido")
def pedido():

    usuarios = requests.get("http://usuarios:5001/usuarios").json()
    productos = requests.get("http://productos:5002/productos").json()

    return jsonify({
        "usuario": usuarios[0],
        "producto": productos[0],
        "estado": "CREADO"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5003)
