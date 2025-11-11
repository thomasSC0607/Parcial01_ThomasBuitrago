from flask import Flask, jsonify
import math

app = Flask(__name__)

@app.route('/factorial/<int:num>', methods=['GET'])
def calcular_factorial(num):
    resultado = math.factorial(num)
    etiqueta = "par" if resultado % 2 == 0 else "impar"
    
    response = {
        "numero": num,
        "factorial": resultado,
        "etiqueta": etiqueta
    }
    return jsonify(response)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
