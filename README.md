# BlogHub Backend

A robust and scalable backend for a blog application, built with Python, FastAPI, and PostgreSQL.

## 🚀 Features

- **User Authentication**: Secure registration and login using JWT (JSON Web Tokens).
- **Blog Posts**: Create, read, update, and delete blog posts.
- **Comments**: Add comments to posts and delete them (with owner permissions).
- **Likes**: Like and unlike posts.
- **Permission System**:
    - Only the post owner can delete their post.
    - Post owners can delete any comment on their post.
    - Comment owners can delete their own comments.
- **Dockerized**: Fully containerized application and database for easy deployment.
- **Async Database**: High-performance asynchronous database operations using SQLAlchemy and AsyncPG.

## 🛠️ Tech Stack

- **Framework**: [FastAPI](https://fastapi.tiangolo.com/)
- **Database**: [PostgreSQL](https://www.postgresql.org/)
- **ORM**: [SQLAlchemy](https://www.sqlalchemy.org/) (Async)
- **Migrations**: [Alembic](https://alembic.sqlalchemy.org/)
- **Authentication**: JWT with `python-jose` and `passlib` (Argon2 hashing)
- **Containerization**: [Docker](https://www.docker.com/) & Docker Compose
- **Testing**: [Pytest](https://docs.pytest.org/)
- **Package Manager**: [uv](https://github.com/astral-sh/uv)

## 📋 Prerequisites

- **Docker** and **Docker Compose** (Recommended)
- **Python 3.12+** (If running locally)
- **PostgreSQL** (If running locally)

## ⚡ Quick Start (Docker)

The easiest way to run the application is using Docker.

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/Digitalastra01/BlogHub.git
    cd BlogHub
    ```

2.  **Configure Environment**:
    Copy the example environment file:
    ```bash
    cp .env.example .env
    ```
    *Note: The default values in `.env.example` work out-of-the-box with Docker.*

3.  **Start the Application**:
    ```bash
    docker compose up -d --build
    ```

4.  **Access the API**:
    - **API Root**: [http://localhost:8002/](http://localhost:8002/)
    - **Interactive Docs (Swagger UI)**: [http://localhost:8002/docs](http://localhost:8002/docs)
    - **ReDoc**: [http://localhost:8002/redoc](http://localhost:8002/redoc)

## 🔧 Local Development Setup

If you prefer to run it without Docker:

1.  **Install `uv`**:
    ```bash
    curl -LsSf https://astral.sh/uv/install.sh | sh
    ```

2.  **Install Dependencies**:
    ```bash
    uv sync
    ```

3.  **Configure Environment**:
    - Copy `.env.example` to `.env`.
    - Update `DATABASE_URL` in `.env` to point to your local PostgreSQL instance (e.g., `postgresql+asyncpg://user:password@localhost:5432/bloghub`).

4.  **Run Migrations**:
    ```bash
    uv run alembic upgrade head
    ```

5.  **Start the Server**:
    ```bash
    uv run uvicorn app.main:app --reload
    ```
    The API will be available at [http://localhost:8000](http://localhost:8000).

## 🧪 Running Tests

To run the automated test suite:

```bash
PYTHONPATH=. uv run pytest
```

## 📂 Project Structure

```
.
├── alembic/                # Database migrations
├── app/
│   ├── api/                # API endpoints and dependencies
│   ├── core/               # Config and security settings
│   ├── db/                 # Database connection and base models
│   ├── models/             # SQLAlchemy database models
│   ├── schemas/            # Pydantic schemas (Request/Response models)
│   └── main.py             # Application entry point
├── tests/                  # Pytest tests
├── .env.example            # Environment variable template
├── docker-compose.yml      # Docker Compose configuration
├── Dockerfile              # Docker image definition
└── pyproject.toml          # Project dependencies and config
```

## 📡 API Endpoints

### Auth
- `POST /api/v1/auth/register`: Register a new user.
- `POST /api/v1/auth/login`: Login to get an access token.

### Posts
- `GET /api/v1/posts/`: Get all posts.
- `POST /api/v1/posts/`: Create a new post.
- `GET /api/v1/posts/{id}`: Get a specific post.
- `DELETE /api/v1/posts/{id}`: Delete a post.
- `POST /api/v1/posts/{id}/like`: Like or unlike a post.

### Comments
- `POST /api/v1/posts/{id}/comments`: Add a comment to a post.
- `DELETE /api/v1/comments/{id}`: Delete a comment.
