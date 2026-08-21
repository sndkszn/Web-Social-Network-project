# SNDK

<p align="center">
  <strong>A social network backend built with FastAPI and PostgreSQL.</strong><br>
  <sub>Educational / Study Project</sub>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white">
  <img src="https://img.shields.io/badge/FastAPI-API-009688?logo=fastapi&logoColor=white">
  <img src="https://img.shields.io/badge/PostgreSQL-Database-4169E1?logo=postgresql&logoColor=white">
  <img src="https://img.shields.io/badge/SQLAlchemy-ORM-D71F00?logo=sqlalchemy&logoColor=white">
  <img src="https://img.shields.io/badge/JWT-Authentication-000000">
  <img src="https://img.shields.io/badge/Status-Study%20Project-success">
</p>

---

## 📖 About

**SNDK** is an educational social network backend created to practice modern Python backend development.

The project provides a REST API for users, posts, likes and comments, with JWT authentication and PostgreSQL persistence.

> 🎓 **This is a study project.**  
> It is designed for learning backend architecture, REST APIs, authentication, ORM, relational databases and API design — not for production use.

---

## ✨ Features

| Area | Functionality |
|---|---|
| 👤 **Users** | Registration, profiles, user lookup, user list, account deletion |
| 🔐 **Auth** | Password hashing, OAuth2 password flow, JWT Bearer tokens |
| 📝 **Posts** | Create, read, edit title/body, delete |
| ❤️ **Likes** | Like / unlike posts, duplicate-like protection |
| 💬 **Comments** | Create, read, edit and delete comments |
| 🗄️ **Database** | PostgreSQL + SQLAlchemy ORM |
| 📚 **API Docs** | Automatic Swagger UI and ReDoc |

---

## 🛠️ Tech Stack

```text
┌───────────────────────────────────────────────┐
│                    SNDK                       │
├───────────────────────────────────────────────┤
│ Python        → Backend language              │
│ FastAPI       → REST API framework            │
│ Uvicorn       → ASGI server                   │
│ PostgreSQL    → Relational database           │
│ SQLAlchemy    → ORM                           │
│ Pydantic      → Validation / serialization    │
│ PyJWT         → JWT tokens                     │
│ pwdlib        → Password hashing               │
│ python-dotenv → Environment configuration      │
└───────────────────────────────────────────────┘
```

---

## 🏗️ Architecture

```mermaid
flowchart LR
    Client["🌐 Client"] --> API["⚡ FastAPI"]

    API --> Auth["🔐 auth.py"]
    API --> Schema["📦 schemas.py"]
    API --> Models["🗃️ models.py"]
    API --> DB["🔌 database.py"]

    Auth --> Models
    DB --> PostgreSQL[("🐘 PostgreSQL")]
    Models --> PostgreSQL
```

### Request flow

```mermaid
sequenceDiagram
    participant C as Client
    participant A as SNDK API
    participant D as PostgreSQL

    C->>A: HTTP Request
    A->>A: Validate JWT
    A->>D: SQLAlchemy Query
    D-->>A: Result
    A-->>C: JSON Response
```

---

## 🗂️ Project Structure

```text
sndk/
├── app.py          # FastAPI application & endpoints
├── auth.py         # Password hashing & JWT authentication
├── database.py     # PostgreSQL / SQLAlchemy configuration
├── models.py       # Database models & relationships
├── schemas.py      # Pydantic API schemas
├── .env            # Local configuration (do not commit)
└── README.md
```

---

## 🗄️ Database Design

SNDK uses four related entities:

```mermaid
erDiagram
    USER ||--o{ POST : creates
    USER ||--o{ LIKE : gives
    USER ||--o{ COMMENT : writes
    POST ||--o{ LIKE : receives
    POST ||--o{ COMMENT : contains

    USER {
        int id PK
        string username UK
        string hashed_password
        string name
        int age
    }

    POST {
        int id PK
        string title
        string body
        int author_id FK
    }

    LIKE {
        int id PK
        int post_id FK
        int user_id FK
    }

    COMMENT {
        int id PK
        int post_id FK
        int author_id FK
        string text
    }
```

The `likes` table uses a unique `(post_id, user_id)` constraint, preventing duplicate likes for the same user and post.

---

## 🔐 Authentication

```mermaid
flowchart LR
    R["Register"] --> H["Hash password"]
    H --> U["Store user"]

    L["Login"] --> V["Verify password"]
    V --> T["Create JWT"]
    T --> B["Bearer token"]

    B --> P["Protected request"]
    P --> X["Validate JWT"]
    X --> M["Current user"]
```

JWT configuration:

```text
Algorithm: HS256
Token lifetime: 60 minutes
Secret: SECRET_KEY environment variable
```

---

## 🌐 API

### Authentication

| Method | Endpoint | Auth | Description |
|---|---|:---:|---|
| `POST` | `/register` | — | Create an account |
| `POST` | `/login` | — | Get JWT access token |

### Users

| Method | Endpoint | Auth | Description |
|---|---|:---:|---|
| `GET` | `/users/me` | ✓ | Current user |
| `GET` | `/users/{user_id}` | — | Get user |
| `GET` | `/users/` | — | List users |
| `DELETE` | `/users/delete_account` | ✓ | Delete account |

### Posts

| Method | Endpoint | Auth | Description |
|---|---|:---:|---|
| `POST` | `/posts/` | ✓ | Create post |
| `GET` | `/posts/` | ✓ | Get posts |
| `GET` | `/posts/{username}` | — | User's posts |
| `PATCH` | `/posts/{post_id}/{body}` | ✓ | Edit body |
| `PATCH` | `/posts/{post_id}/{title}` | ✓ | Edit title |
| `DELETE` | `/posts/{post_id}` | ✓ | Delete post |

### Interactions

| Method | Endpoint | Auth | Description |
|---|---|:---:|---|
| `POST` | `/posts/{post_id}/likes` | ✓ | Like / unlike |
| `POST` | `/posts/{post_id}/comment` | ✓ | Add comment |
| `GET` | `/posts/{post_id}/comments` | — | Get comments |
| `PATCH` | `/posts/{post_id}/comment/{comment_id}` | ✓ | Edit comment |
| `DELETE` | `/posts/{post_id}/comment/{comment_id}` | ✓ | Delete comment |

---

## 🚀 Getting Started

### Requirements

- Python 3.10+
- PostgreSQL
- `pip`

### 1. Install dependencies

```bash
pip install fastapi uvicorn sqlalchemy psycopg2-binary python-dotenv pyjwt pwdlib
```

### 2. Configure `.env`

```env
DB_USER=your_user
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
DB_NAME=sndk_db

SECRET_KEY=your_long_random_secret
```

Alternatively:

```env
DATABASE_URL=postgresql://user:password@localhost:5432/sndk_db
```

### 3. Start the API

```bash
uvicorn app:app --reload
```

### 4. Open API documentation

**Swagger UI**

```text
http://127.0.0.1:8000/docs
```

**ReDoc**

```text
http://127.0.0.1:8000/redoc
```

---

## 🔄 Example Flow

```text
Register
   │
   ▼
 Login ──────► JWT Token
   │
   ▼
Create Post
   │
   ├────► ❤️ Like
   │
   └────► 💬 Comment
             │
             ▼
        Edit / Delete
```

---

## 📌 Example Post

```json
{
  "id": 1,
  "title": "Hello SNDK",
  "body": "My first post!",
  "author_id": 1,
  "likes_count": 5,
  "comment_count": 2,
  "is_liked": true
}
```

---

## 🎯 Learning Goals

This project was created to practice:

- 🐍 Python backend development
- ⚡ FastAPI and REST API design
- 🔐 JWT authentication
- 🔑 Secure password hashing
- 🗃️ SQLAlchemy ORM
- 🐘 PostgreSQL database design
- 📦 Pydantic schemas
- 🔗 Database relationships
- 🧩 Authorization and ownership checks
- 📖 Automatic API documentation
- 🌱 Structuring a backend project

---

## ⚠️ Study Project

SNDK is intentionally a **learning-oriented implementation**.

Before using an API like this in production, additional work would be required, including:

- stricter CORS configuration
- database migrations
- automated tests
- rate limiting
- production secret management
- logging and monitoring
- stronger API validation
- production deployment configuration
- additional security review

---

## 🔮 Future Ideas

```mermaid
mindmap
    root((SNDK))
        👥 Social Graph
            Followers
            Following
        💬 Communication
            Direct Messages
            Notifications
        🖼️ Media
            Images
            Videos
        🔎 Discovery
            Search
            Hashtags
            Trending
        🛡️ Security
            Email Verification
            Password Reset
            Refresh Tokens
```

---

## 📄 License

No license is currently specified.

This repository is primarily intended as a **personal educational / study project**.

---

<p align="center">
  <strong>Built for learning. Built with Python. Built as SNDK.</strong>
</p>
