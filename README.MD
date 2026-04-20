# 🏦 API Bancária Assíncrona com FastAPI

Este projeto é uma API de sistema bancário desenvolvida para o desafio da DIO, focada em operações assíncronas, segurança com JWT e validação de dados.

## 🚀 Funcionalidades

- Cadastro de Usuários: Sistema de hash de senhas com bcrypt.
- Autenticação: Login seguro utilizando tokens JWT (OAuth2 Password Flow).
- Operações Bancárias: - Depósitos validados.
    - Saques com verificação de saldo em tempo real.
    - Extrato consolidado com histórico de transações.
- Segurança: Isolamento de dados entre contas (um usuário só acessa o seu próprio extrato).

## 🛠️ Tecnologias e Bibliotecas

- [FastAPI](https://fastapi.tiangolo.com/) - Framework web moderno e rápido.
- [Pydantic](https://docs.pydantic.dev/) - Validação de dados e Schemas.
- [Poetry](https://python-poetry.org/) - Gerenciamento de dependências.
- [PyJWT](https://pyjwt.readthedocs.io/) - Geração e validação de tokens.
- [python-multipart](https://andrew-d.github.io/python-multipart/) - Suporte a formulários no Swagger.

## 📦 Como Rodar o Projeto

1. Clone o repositório:
   git clone [https://github.com/luizf10/api_bancaria_fastapi]
   cd seu-repositorio
   
2. Instale as dependências com Poetry:
poetry install

3. Configure as variáveis de ambiente:
Renomeie o arquivo .env.example para .env.
Defina sua SECRET_KEY dentro do arquivo.

4. Inicie o servidor:
poetry run uvicorn main:app --reload

5. Acesse a documentação:
Abra o navegador em http://127.0.0.1:8000/docs para testar as rotas via Swagger UI.