from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/diagnostico', methods=['POST'])
def diagnostico():
    try:
        
        dados = request.get_json()
        
        
        if 'sintomas' not in dados:
            return jsonify({"erro": "Sintomas não fornecidos."}), 400
        
        sintomas = dados['sintomas']

        

        
        return jsonify({"diagnostico": "Possível diagnóstico: Gripe"})

    except Exception as e:
        return jsonify({"erro": f"Erro no processamento da requisição: {str(e)}"}), 400

if __name__ == '__main__':
    app.run(debug=True)
