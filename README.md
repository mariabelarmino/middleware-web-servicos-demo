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

```bash
# 1. Crie o ambiente virtual usando o lançador 'py'
py -m venv venv

# 2. Ative o ambiente virtual
.\venv\Scripts\activate
