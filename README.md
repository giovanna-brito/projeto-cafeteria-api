# ☕ Cafeteria API

API back end de um sistema de pedidos para uma cafeteria fictícia.

A API tem dois lados:

- **Empresa:** cadastra, edita e remove produtos e preços do cardápio.
- **Cliente:** consulta o cardápio e monta o próprio pedido.

## Tecnologias

- Python 3
- FastAPI
- SQLite (banco de dados)
- Git e GitHub

## Como rodar

```bash
# 1. clonar o repositório
git clone https://github.com/giovanna-brito/projeto-cafeteria-api.git
cd projeto-cafeteria-api

# 2. criar e ativar o ambiente virtual
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Linux/Mac

# 3. instalar as dependências
pip install -r requirements.txt

# 4. iniciar o servidor
uvicorn app.main:app --reload
```

Depois, abra `http://127.0.0.1:8000/docs` para ver a documentação interativa.

## Estrutura do projeto

```
projeto-cafeteria-api/
├── app/
│   ├── main.py          # ponto de entrada da API
│   ├── database.py      # conexão com o banco
│   ├── models.py        # tabelas do banco
│   ├── schemas.py       # formato dos dados que entram e saem
│   └── routers/
│       ├── empresa.py   # rotas da empresa (produtos e preços)
│       └── cliente.py   # rotas do cliente (cardápio e pedidos)
├── tests/
│   └── test_api.py
├── docs/
│   └── escopo.md        # o que o sistema faz
├── requirements.txt
└── README.md
```
## Modelo do banco de dados

![Diagrama do banco de dados](docs/der.png)

## Endpoints planejados

| Método | Rota | Quem usa | O que faz |
|--------|------|----------|-----------|
| POST | `/empresa/produtos` | Empresa | Cadastra produto |
| GET | `/empresa/produtos` | Empresa | Lista produtos |
| PUT | `/empresa/produtos/{id}` | Empresa | Edita produto |
| DELETE | `/empresa/produtos/{id}` | Empresa | Remove produto |
| GET | `/cliente/cardapio` | Cliente | Vê o cardápio |
| POST | `/cliente/pedidos` | Cliente | Cria um pedido |
| GET | `/cliente/pedidos/{id}` | Cliente | Consulta um pedido |

## Status

🚧 Em desenvolvimento.

## Autores

- Giovanna Brito
- Arthur Botinha
