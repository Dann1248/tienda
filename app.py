version: "3.9"

services:

  usuarios:
    build: ./usuarios
    ports:
      - "5001:5001"

  productos:
    build: ./productos
    ports:
      - "5002:5002"

  pedidos:
    build: ./pedidos
    ports:
      - "5003:5003"
