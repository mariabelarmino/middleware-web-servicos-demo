from flask import Flask, request, jsonify
from flask_cors import CORS  # Essencial para comunicação Front-end
import requests

app = Flask(__name__)
CORS(app)  # Permite que o Front-end acesse esta API

# URL do Serviço de Lógica (Serviço B)
SERVICE_URL = 'http://127.0.0.1:5001/traduzir'

@app.route('/processar', methods=['POST'])
def processar_nome():
    """Recebe do Front-end, valida, e encaminha para o Serviço B."""
    
    # 1. RECEBIMENTO DA REQUISIÇÃO (DO NAVEGADOR)
    data = request.json
    nome = data.get('nome', '').strip()

    # 2. MIDDLEWARE DE VALIDAÇÃO (ABSTRAÇÃO E SEGURANÇA)
    if not nome:
        return jsonify({"erro": "O nome não pode ser vazio."}), 400
    if len(nome) > 15:
        # AQUI O MIDDLEWARE INTERCEPTA E ABSTRAI A COMPLEXIDADE
        return jsonify({"erro": "Nome muito longo! Máximo 15 caracteres."}), 400

    # 3. ROTEAMENTO/COMUNICAÇÃO ENTRE SERVIÇOS (INTEROPERABILIDADE)
    try:
        # Envia a requisição para o Serviço de Lógica (Porta 5001)
        response = requests.post(SERVICE_URL, json={'nome': nome})
        
        # 4. TRATAMENTO DA RESPOSTA E RETORNO AO CLIENTE
        if response.status_code == 200:
            servico_data = response.json()
            # Retorna a resposta final, formatada pelo Middleware
            return jsonify({
                "nome_original": nome,
                "resultado": servico_data['resultado'],
                "processado_por": servico_data['servico'],
                "middleware": "Middleware A (Porta 5000) fez o roteamento"
            }), 200
        else:
            return jsonify({"erro": "Erro interno do Serviço B."}), 500

    except requests.exceptions.ConnectionError:
        # Caso o Serviço B esteja fora do ar (DEMONSTRA RESILIÊNCIA)
        return jsonify({"erro": "Erro: Serviço de Lógica (Porta 5001) indisponível."}), 503

if __name__ == '__main__':
    # Roda o Middleware na porta 5000
    app.run(port=5000)