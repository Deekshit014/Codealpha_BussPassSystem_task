# 🚌 Bus Pass Booking System (FastAPI + PostgreSQL + Docker)

A simple, containerized Bus Pass Booking System built using **FastAPI**, **PostgreSQL**, and **Docker Compose**.
This setup lets you run the whole system locally with one command — no manual setup needed.

---

## 🚀 Project Overview
This project provides:
- **FastAPI** backend for managing bus bookings  
- **PostgreSQL** database (auto-initialized with `schema.sql`)  
- **Docker Compose** configuration for easy local testing  
- Ready to deploy with Kubernetes manifests & CI workflow  

---

## ⚙️ Tech Stack
- **Backend:** FastAPI (Python 3.11)
- **Database:** PostgreSQL 15
- **Containerization:** Docker & Docker Compose
- **Deployment:** Kubernetes manifests
- **Testing:** k6 load test

---

## 🧩 Setup & Run

### 🪄 Step 1 — Clone or unzip the project
```bash
cd CodeAlpha_BussPassSystem
```

---

### 🐳 Step 2 — Start the services
First build (only once):
```bash
docker compose up --build
```

After the first time, just use:
```bash
docker compose up
```

To run quietly in background:
```bash
docker compose up -d
```

Stop all services:
```bash
docker compose down
```

---

### 🌐 Step 3 — Open FastAPI Docs
Once running, open:
```bash
start http://localhost:8000/docs
```

You’ll see the **interactive API Swagger UI** —  
you can test all endpoints directly in your browser.

---

### 🧪 Step 4 — Example Test
In the docs, open `POST /api/v1/bookings` → “Try it out” →  
Paste this JSON:
```json
{
  "user_id": "00000000-0000-0000-0000-000000000001",
  "trip_id": "00000000-0000-0000-0000-000000000010",
  "price_cents": 1500
}
```
Then click **Execute** — if you get a JSON response, it’s working ✅

---

## 💡 Common Commands
|          Action          |          Command            |
|--------------------------|-----------------------------|
| Build & run all services | `docker compose up --build` |
| Run without rebuilding   | `docker compose up`         |
| Run in background        | `docker compose up -d`      |
| Stop & remove containers | `docker compose down`       |
| View logs                | `docker compose logs -f`    |

---

## 🧠 Notes
- The database schema is automatically applied from `schema.sql`.
- Edit `booking_service` code and restart container to see changes.
- FastAPI reloads automatically with `--reload`.
