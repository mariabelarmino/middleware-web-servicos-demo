from flask import Flask, request, jsonify

app = Flask(__name__)

# A lógica de negócio reside aqui
def traduzir_nome(nome):
    """Simula uma tradução simples"""
    traducoes = {
        "pedro": "Peter",
        "maria": "Mary",
        "nycole": "Nicole"
    }
    # Retorna a tradução se existir, senão retorna o nome em maiúsculas com um prefixo
    return traducoes.get(nome.lower(), f"TRADUZIDO-{nome.upper()}")

@app.route('/traduzir', methods=['POST'])
def handle_traduzir():
    # 1. O Middleware envia o dado em JSON
    data = request.json
    nome = data.get('nome', '')
    
    # 2. Processa a lógica
    nome_traduzido = traduzir_nome(nome)
    
    # 3. Retorna a resposta
    return jsonify({
        "status": "sucesso",
        "resultado": nome_traduzido,
        "servico": "Serviço de Lógica de Negócio B (Porta 5001)"
    }), 200

if __name__ == '__main__':
    # Roda o serviço na porta 5001
    app.run(port=5001)