# Aplicación Flask muy simple — cada línea tiene un comentario explicativo
from flask import Flask, jsonify

# Creamos la instancia de la aplicación Flask
app = Flask(__name__)


@app.route("/")
# Definimos la ruta raíz que devolverá un JSON
def hello():
    # Devolvemos un objeto JSON con un mensaje
    return jsonify(message="Hola mundo desde Flask en Kubernetes!")


if __name__ == "__main__":
    # Ejecuta la app en todas las interfaces en el puerto 5000
    app.run(host="0.0.0.0", port=5000)
