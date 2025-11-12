# E-commerce Dashboard

Dashboard web para visualização de dados de transações e-commerce usando FastAPI + MySQL + Docker.

## 🚀 Pré-requisitos

- Docker & Docker Compose
- Python 3.11+
- Git

## 📊 Dataset

Baixe o dataset do Kaggle:
- [E-commerce Transactions + Clickstream](https://www.kaggle.com/datasets/wafaaelhusseini/e-commerce-transactions-clickstream)
- Extraia e coloque os arquivos CSV em `raw-data/`

## ⚙️ Setup

1. Clone o repositório:
git clone https://github.com/SEU-USUARIO/ecommerce-dashboard.git
cd ecommerce-dashboar

2. Crie o arquivo `.env`:
cp .env.example .env

3. Suba os containers:
docker-compose up -d

4. Acesse o dashboard:
http://localhost:8000

## 🛠️ Tecnologias

- **Backend**: FastAPI
- **Banco de Dados**: MySQL 8.0
- **Containerização**: Docker
- **ORM**: SQLAlchemy