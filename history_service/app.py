from flask import Flask, request, jsonify
from datetime import datetime

app = Flask(__name__)

# Aquí almacenaremos el historial temporalmente
historial = []

@app.route('/history', methods=['POST'])
def guardar_historial():
    data = request.get_json()

    # Añadimos la fecha y hora del registro
    data["timestamp"] = datetime.now().isoformat()
    historial.append(data)

    return jsonify({
        "mensaje": "Historial guardado exitosamente",
        "total_registros": len(historial)
    }), 201


@app.route('/history', methods=['GET'])
def obtener_historial():
    return jsonify(historial)


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)
