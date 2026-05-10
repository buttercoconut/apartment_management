# README.md
# Apartment Management Backend

This repository contains the backend implementation for the Apartment Management system. It is built with **FastAPI** and uses **SQLAlchemy** with an async PostgreSQL driver.

## Features
- CRUD for residents and complaints
- Async database access
- Dockerized for easy deployment
- Basic authentication placeholder (to be expanded)

## Getting Started

```bash
# Build the Docker image
docker build -t apartment-backend .

# Run the container
docker run -p 8000:8000 apartment-backend
```

The API will be available at `http://localhost:8000/docs`.

## Development

```bash
# Install dependencies
pip install -r requirements.txt

# Run the app locally
uvicorn app.main:app --reload
```

## Database Migrations

Alembic is configured for migrations. Run:

```bash
alembic upgrade head
```

## License
MIT
