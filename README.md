# SNDK

<p align="center">

<strong>Social Network API & Web Interface</strong><br> <sub>Educational / Study Project</sub>

</p>

<p align="center">

  <img src="https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white">
  <img src="https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white">
  <img src="https://img.shields.io/badge/PostgreSQL-4169E1?logo=postgresql&logoColor=white">
  <img src="https://img.shields.io/badge/SQLAlchemy-D71F00?logo=sqlalchemy&logoColor=white">
  <img src="https://img.shields.io/badge/Docker-2496ED?logo=docker&logoColor=white">
  <img src="https://img.shields.io/badge/JWT-000000">
  <img src="https://img.shields.io/badge/Frontend-HTML%2FCSS%2FJS-E34F26?logo=html5&logoColor=white">

</p>

---

## 📖 About

**SNDK** is a social network created as a **study project** for learning backend development, REST APIs, authentication, databases, Docker and frontend integration.

The **backend was developed manually by me**. The **HTML/CSS/JavaScript frontend was created with AI assistance** and connected to the backend API.

---

## ✨ Main Features

| Area        | Features                                                   |
| ----------- | ---------------------------------------------------------- |
| 👤 Users    | Registration, login, profiles, user list, account deletion |
| 🔐 Auth     | JWT Bearer, OAuth2 password flow, password hashing         |
| 📝 Posts    | Create, view, edit, delete, user posts                     |
| ❤️ Likes    | Like / unlike, counters, duplicate protection              |
| 💬 Comments | Create, view, edit and delete                              |
| 🎨 Frontend | Responsive UI, feed, profiles, community, RU/EN, demo mode |
| 🐳 DevOps   | Docker, Docker Compose, `.env` configuration               |

---

## 🛠️ Tech Stack

| Technology                  | Purpose                           |
| --------------------------- | --------------------------------- |
| **Python + FastAPI**        | Backend & REST API                |
| **PostgreSQL + SQLAlchemy** | Database & ORM                    |
| **Pydantic**                | Validation / schemas              |
| **JWT + pwdlib**            | Authentication & password hashing |
| **Uvicorn**                 | ASGI server                       |
| **HTML / CSS / JavaScript** | Frontend                          |
| **Docker / Docker Compose** | Local environment & containers    |
| **`.env`**                  | Configuration & secrets           |
| **AI assistance**           | Frontend creation                 |

---

## 🗂️ Structure

```text
sndk/

├── app.py
├── auth.py
├── database.py
├── models.py
├── schemas.py
├── index.html
├── Dockerfile
├── docker-compose.yml
├── .env
└── README.md
```

---

## 🗄️ Database

Main entities:

```text
User
 ├── Posts
 ├── Likes
 └── Comments

Post
 ├── Likes
 └── Comments
```

Post/user relationships are handled with SQLAlchemy and PostgreSQL.

---

## 🌐 API

| Method   | Endpoint                                | Purpose        |
| -------- | --------------------------------------- | -------------- |
| `POST`   | `/register`                             | Register       |
| `POST`   | `/login`                                | Login / JWT    |
| `GET`    | `/users/me`                             | Current user   |
| `GET`    | `/users/`                               | Users          |
| `DELETE` | `/users/delete_account`                 | Delete account |
| `POST`   | `/posts/`                               | Create post    |
| `GET`    | `/posts/`                               | Get posts      |
| `GET`    | `/posts/{username}`                     | User posts     |
| `PATCH`  | `/posts/{post_id}/{body}`               | Edit body      |
| `PATCH`  | `/posts/{post_id}/{title}`              | Edit title     |
| `DELETE` | `/posts/{post_id}`                      | Delete post    |
| `POST`   | `/posts/{post_id}/likes`                | Like / unlike  |
| `POST`   | `/posts/{post_id}/comment`              | Add comment    |
| `GET`    | `/posts/{post_id}/comments`             | Get comments   |
| `PATCH`  | `/posts/{post_id}/comment/{comment_id}` | Edit comment   |
| `DELETE` | `/posts/{post_id}/comment/{comment_id}` | Delete comment |

---

## 🚀 Run Locally

### Requirements

* Python 3.10+
* Docker + Docker Compose
* Modern browser

Create/configure your `.env` file first:

```env
DB_USER=your_user

DB_PASSWORD=your_password

DB_HOST=localhost

DB_PORT=5432

DB_NAME=sndk_db

SECRET_KEY=your_long_random_secret
```

Then run:

```bash
docker compose up --build
```

Stop containers:

```bash
docker compose down
```

> The exact container ports and environment names are defined by your `docker-compose.yml`. Keep the `.env` values consistent with that configuration.

---

## 🎨 Frontend

Open `index.html` in a browser.

By default, the frontend connects to:

```text
http://localhost:8000
```

The API URL can also be changed in the frontend settings. The frontend uses `fetch()` and JWT Bearer authentication.

For local development:

```text
Frontend → http://localhost:8000 → FastAPI
```

---

## 📚 API Docs

After starting the backend:

```text
Swagger → http://127.0.0.1:8000/docs

ReDoc   → http://127.0.0.1:8000/redoc
```

---

## 🎯 Learning Goals

```text
Python
  ↓
FastAPI / REST
  ↓
JWT Authentication
  ↓
SQLAlchemy + PostgreSQL
  ↓
Docker / Compose
  ↓
Frontend ↔ API Integration
```

The backend is the main part I developed myself. AI was used mainly to assist with creating the HTML frontend and UI interactions.

---

## ⚠️ Educational Project

SNDK is **not production-ready**. It is intended for learning and experimentation.

A production deployment would require additional testing, migrations, rate limiting, stricter CORS, monitoring, secure secret management and a full security review.

---

## 🔮 Future Ideas

* Followers / following
* Direct messages
* Notifications
* Image / video uploads
* Search and hashtags
* Email verification
* Password reset

---

<p align="center">

<strong>Built to learn. Built with FastAPI. Built as SNDK.</strong>

</p>
