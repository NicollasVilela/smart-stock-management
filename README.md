# Estoque Inteligente

![Testes](https://github.com/NicollasVilela/smart-stock-management/actions/workflows/tests.yml/badge.svg)

API REST e painel web para controle de estoque, cálculo de preço de venda e sugestão de reposição de produtos.

**Stack:** Python · FastAPI · SQLAlchemy · PostgreSQL · Pytest · React + TypeScript · Docker

## O que o projeto faz

- Cadastro, listagem e consulta de produtos
- Atualização da quantidade em estoque
- Preço de venda calculado a partir do custo e da margem de lucro
- Sugestão de reposição: quando a quantidade chega ao estoque mínimo, sugere repor até o dobro do mínimo
- Documentação automática da API pelo Swagger (`/docs`)

## Arquitetura

```
backend/
├── app/
│   ├── routes/      # endpoints HTTP (produtos, estoque, previsões)
│   ├── services/    # regras de negócio puras, sem dependência de banco
│   ├── database/    # conexão SQLAlchemy e modelos
│   └── main.py
└── tests/           # testes unitários (services) e de API (TestClient)
frontend/            # painel React + TypeScript que consome a API
```

As regras de negócio ficam em `services/` como funções puras. Assim elas são testadas isoladamente, e as rotas cuidam apenas de HTTP e persistência.

## Endpoints

| Método | Rota | Descrição |
|---|---|---|
| GET | `/` | Health check |
| POST | `/produtos/` | Cadastra produto e retorna o preço de venda |
| GET | `/produtos/` | Lista produtos com preço de venda |
| GET | `/produtos/{id}` | Busca um produto |
| PATCH | `/estoque/{id}` | Atualiza a quantidade em estoque |
| GET | `/previsoes/reposicao` | Lista sugestões de reposição |

## Como executar

Com Docker (API + PostgreSQL):

```bash
cp .env.example .env
docker compose up --build
# API em http://localhost:8000/docs
```

Localmente (usa SQLite por padrão):

```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Frontend:

```bash
cd frontend
npm install
npm run dev
```

## Testes

```bash
cd backend
pip install -r requirements-dev.txt
pytest
```

Os testes de API usam um banco SQLite em memória, com a dependência `get_db` substituída. O GitHub Actions roda a suíte a cada push.

## Próximos passos

- Migrations com Alembic
- Paginação e filtros na listagem
- Histórico de movimentações de estoque
