# 🔐 Secure Log Monitoring & Anomaly Detection System

## 📌 Overview

I built this project to understand how backend systems process logs and detect suspicious activities. The system reads log files, stores them in a database, and identifies patterns like repeated failed login attempts. I also implemented JWT-based authentication to secure the APIs.

---

## 🚀 Features

* 🔐 JWT Authentication (Register/Login system)
* 📄 Log parsing from text files
* 🗄️ Database storage using SQLite & SQLAlchemy
* ⚠️ Error detection and analysis
* 🤖 Anomaly detection (failed login attempts)
* 🌐 REST APIs built using FastAPI
* 🧱 Modular backend structure (routes, services, models)

---

## 🛠️ Tech Stack

* Python
* FastAPI
* SQLAlchemy
* SQLite
* JWT (python-jose, passlib)
* Uvicorn

---

## 📂 Project Structure

```
log-monitoring/
│
├── app/
│   ├── main.py
│   ├── api/
│   │   └── routes.py
│   ├── core/
│   │   ├── security.py
│   │   └── auth.py
│   ├── db/
│   │   └── database.py
│   ├── models/
│   │   ├── log_model.py
│   │   └── user_model.py
│   ├── services/
│   │   ├── parser.py
│   │   └── anomaly.py
│
├── logs/
│   └── sample.log
│
├── screenshots/
│   ├── swagger.png
│   ├── login.png
│   ├── analyze.png
│   └── logs.png
│
├── requirements.txt
└── README.md
```

---

## ▶️ How to Run

```bash
git clone https://github.com/Dileep1704/log-monitoring-system.git
cd log-monitoring-system

python -m venv venv
venv\Scripts\activate

pip install -r requirements.txt
python -m uvicorn app.main:app --reload
```

---

## 🌐 API Documentation

After running the server:

👉 http://127.0.0.1:8000/docs

---

## 🔑 API Endpoints

### Authentication

* `POST /register`
* `POST /login`

### Log APIs

* `GET /analyze` (Protected)
* `GET /logs` (Protected)

---

## 🔐 Authentication Flow

1. Register a user
2. Login to get access token
3. Click **Authorize** in Swagger
4. Enter:

```
Bearer YOUR_ACCESS_TOKEN
```

---

## 📸 Screenshots

### Swagger UI

![Swagger](screenshots/swagger.png)

### JWT Login

![Login](screenshots/login.png)

### Analyze Logs

![Analyze](screenshots/analyze.png)

### Logs API

![Logs](screenshots/logs.png)

---

## 📊 Sample Output

```json
{
  "user": "admin",
  "total_logs": 3,
  "error_count": 2,
  "anomaly": {
    "anomaly": true,
    "reason": "Multiple failed login attempts",
    "count": 2
  }
}
```

---

## 📊 Why I Built This

I wanted to build a project that simulates real-world backend systems used in domains like banking, where monitoring logs and detecting unusual patterns is important for security and fraud prevention.

---

## 🧠 What I Learned

* Building backend APIs using FastAPI
* Implementing JWT authentication
* Structuring a scalable backend project
* Working with databases using SQLAlchemy
* Debugging real-world issues (like dependency conflicts)
