# Inventory Management API

FastAPI-based inventory management system.

## Features

- User registration and login
- JWT authentication
- Product management
- Category management
- Multiple inventory locations
- Stock management
- Add stock
- Remove stock
- Swagger API documentation

## Tech Stack

- Python
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic
- JWT

## Run locally

python -m venv venv

# Windows
venv\Scripts\activate

pip install -r requirements.txt

uvicorn app.main:app --reload

## You should see:

Uvicorn running on http://127.0.0.1:8000

### Swagger UI

http://127.0.0.1:8000/docs

## ReDoc

http://127.0.0.1:8000/redoc