# Blog API with Authors and Posts

A RESTful Blog API built using FastAPI that manages Authors and their Posts with a one-to-many relationship.

## Features
- Create, read, and delete authors
- Create, read, and delete posts
- One-to-many relationship (Author → Posts)
- Nested endpoint to fetch posts by author
- Input validation using Pydantic
- Interactive API documentation using Swagger UI

## Tech Stack
- FastAPI
- SQLAlchemy ORM
- SQLite
- Pydantic

## How to Run the Project

```bash
python -m venv venv
source venv/Scripts/activate
pip install -r requirements.txt
uvicorn main:app --reload
