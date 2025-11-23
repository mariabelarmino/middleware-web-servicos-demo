# 🚀 Middleware Web/Serviços: Demonstração de Roteamento e Interoperabilidade

[![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Framework-Flask-black?logo=flask)](https://flask.palletsprojects.com/)
[![License](https://img.shields.io/badge/License-MIT-green)](https://opensource.org/licenses/MIT)

## 🎯 Sobre o Projeto

Este repositório contém uma prova de conceito (PoC) simples e funcional para demonstrar o papel e as funcionalidades do **Middleware Baseado em Web/Serviços** em uma arquitetura distribuída.

O projeto utiliza duas APIs em **Python (Flask)** rodando em portas distintas, simulando sistemas independentes, com o Middleware atuando como o orquestrador e *proxy*.

### O que o projeto demonstra:

* **Abstração de Complexidade:** O Front-end só conhece a API do Middleware (Porta 5000).
* **Roteamento (Routing):** O Middleware recebe a requisição e a encaminha para o Serviço de Lógica correto.
* **Interoperabilidade:** Sistemas diferentes (Middleware e Serviço de Lógica) se comunicando via protocolo **REST (JSON)**.

---

## 🛠️ Estrutura do Projeto

O projeto é dividido em três componentes principais:

| Componente | Função | Porta |
| :--- | :--- | :--- |
| `frontend/index.html` | Interface do Usuário (Cliente). Envia requisições POST via Fetch/AJAX. | N/A (Aberto no navegador) |
| `middleware/app_middleware.py` | **MIDDLEWARE/PROXY**. Recebe do Front-end, aplica validação e roteia para o Serviço de Lógica. | **5000** |
| `service/app_service.py` | **SERVIÇO DE LÓGICA DE NEGÓCIO**. Contém a lógica de tradução. | **5001** |

---

## ⚙️ Instalação e Configuração (Setup)

Siga os passos abaixo para configurar e rodar o ambiente. Recomenda-se o uso de um **Ambiente Virtual (`venv`)**.

### 1. Pré-requisitos

Certifique-se de ter o [Python 3.x](https://www.python.org/downloads/) instalado no seu sistema.

### 2. Navegação e Criação do Ambiente Virtual

Abra o terminal na pasta raiz do projeto (`middleware-web-servicos-demo`):

# 1. Crie o ambiente virtual usando o lançador 'py'
py -m venv venv

# 2. Ative o ambiente virtual
.\venv\Scripts\activate


### 3. Instalação das Dependências

Com o ambiente `(venv)` ativo, instale as bibliotecas necessárias:

pip install -r requirements.txt


O arquivo `requirements.txt` contém: `Flask`, `requests`, `flask-cors`.

-----

## 🚀 Executando a Demonstração

Para simular a arquitetura distribuída, você deve ter **DOIS TERMINAIS** abertos simultaneamente, ambos com o ambiente `(venv)` ativo.

### 1. Iniciar o Serviço de Lógica (Terminal 1)

Execute o serviço que contém a lógica de negócio (tradução):

python service/app_service.py 

> **Status Esperado:** Running on https://www.google.com/search?q=http://127.0.0.1:5001/

### 2. Iniciar o Middleware/Proxy (Terminal 2)

Execute o Middleware que fará o roteamento:

python middleware/app_middleware.py

> **Status Esperado:** Running on https://www.google.com/search?q=http://127.0.0.1:5000/

### 3. Acessar o Front-end

Com ambos os servidores rodando, abra o arquivo `frontend/index.html` diretamente no seu navegador.

## 🧪 Teste e Demonstração de Conceitos

Use a interface no navegador para testar os seguintes cenários:

| Entrada | Resultado Esperado | Conceito Demonstrado |
| :--- | :--- | :--- |
| **`Pedro`** ou **`Maria`** | Retorna o nome mapeado (ex: Peter) | Roteamento Básico e Interoperabilidade. |
| **`Joao`** | Retorna `TRADUZIDO-JOAO` | Serviço de Lógica de Negócio (Regra Padrão). |
| **Nome Longo** (Ex: Mais de 15 caracteres) | Erro do Middleware (Status 400) | **Middleware de Validação** e **Abstração** (Não chama o serviço de lógica). |

-----

## 🧑‍💻 Desenvolvedores

  * [Maria Luiza Alves]((https://github.com/mariabelarmino))
  * [Nycole Paulino](https://github.com/NycolePaulino)
  * [Pedro Almeida](https://github.com/PeedroHAlmeida)
