# API de Cadastro de Clientes

API REST desenvolvida em Python utilizando Flask para gerenciamento de clientes, com autenticação baseada em token JWT e integração com banco de dados PostgreSQL.

## Tecnologias Utilizadas

- Python
- Flask
- SQLAlchemy
- PostgreSQL
- JWT
- Flask-Bcrypt
- Python-Dotenv

## Funcionalidades

- Cadastro de clientes
- Autenticação de usuários
- Geração de token JWT
- Rotas protegidas
- Listagem de clientes
- Atualização de clientes
- Exclusão de clientes
- Sistema de logs da aplicação

## Estrutura do Projeto

```
clientes_api
│
├── app.py
├── routes.py
├── models.py
├── database.py
├── auth.py
├── requirements.txt
└── README.md
```

## Instalação

Clone o repositório:

```
git clone https://github.com/guilherme28-tech/API-clientes-flask.git
```

Acesse a pasta do projeto:

```
cd API-clientes-flask
```

Crie um ambiente virtual:

```
python -m venv venv
```

Ative o ambiente virtual:

```
venv\Scripts\activate
```

Instale as dependências:

```
pip install -r requirements.txt
```

## Configuração

Crie um arquivo `.env` na raiz do projeto:

```
DATABASE_URL=postgresql://usuario:senha@localhost:5432/clientes_db
SECRET_KEY=key_de_segurança
```

## Executando o Projeto

```
python app.py
```

A aplicação estará disponível em:

```
http://127.0.0.1:5000
```

## Endpoints

| Método | Rota | Descrição |
|------|------|------|
| POST | /register | Cadastro de cliente |
| POST | /login | Autenticação e geração de token |
| GET | /clientes | Listagem de clientes |
| PUT | /clientes/id | Atualizar cliente |
| DELETE | /clientes/id | Deletar cliente |

## Exemplos de Requisições

### Cadastro de Cliente

POST /register

Body da requisição:

```json
{
  "nome": "Guilherme",
  "email": "gui@email.com",
  "telefone": "999999999",
  "senha": "123456"
}
```

Resposta:

```json
{
  "message": "O cliente foi cadastrado com sucesso!",
  "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
}
```

### Login

POST /login

Body da requisição:

```json
{
  "email": "gui@email.com",
  "senha": "123456"
}
```

Resposta:

```json
{
  "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
}
```

### Listar Clientes

GET /clientes

Header obrigatório:

```
Authorization: Bearer TOKEN
```

Resposta:

```json
[
  {
    "id": 1,
    "nome": "Guilherme",
    "email": "gui@email.com",
    "telefone": "999999999"
  },
  {
    "id": 3,
    "nome": "Teste",
    "email": "teste@email.com",
    "telefone": "999999988"
  }
]
```

### Atualizar Cliente

PUT /clientes/1

Body da requisição:

```json
{
  "nome": "Guilherme Atualizado",
  "telefone": "888888888"
}
```

Resposta:

```json
{
  "message": "Cliente atualizado com sucesso!"
}
```

### Deletar Cliente

DELETE /clientes/1

Resposta:

```json
{
  "message": "Cliente excluido com sucesso!"
}
```

## Autenticação

As rotas protegidas utilizam token JWT.

O token deve ser enviado no header da requisição no formato:

```
Authorization: Bearer TOKEN
```
