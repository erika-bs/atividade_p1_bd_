1. Criei e ativei uma venv:
   
`python -m venv venv`

`venv/Scripts/activate`

2. Instalei as bibliotecas necessárias usando:
   
`pip install pymongo python-dotenv`

3. Criei um cluster no MongoDB e defini um usuário e senha para acessar o banco de dados.
4. Criei o banco de dados teste_atividade e uma collection chamada alunos.
5. Criei o arquivo `.env` com os dados de login do usuário.
6. Criei o arquivo `config.py` para carregar variáveis de ambiente usando python-dotenv.
7. Criei o arquivo `db.py` para conectar ao MongoDB.
8. Criei o arquivo `crud.py` com funções de create, read, update e delete.
9. Criei o arquivo `main.py` para executar as funções do CRUD.
