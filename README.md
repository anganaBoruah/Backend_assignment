# Backend Developer (Intern) Assignment

This project was developed as part of the Backend Developer (Intern) assignment.  
The focus is on building a secure, scalable backend with role-based access control, along with a basic frontend to demonstrate end-to-end functionality.

---

## 🚀 Overview

The application supports:
- User authentication using JWT
- Role-based access (User / Admin)
- CRUD operations for a secondary entity (Tasks)
- Secure authorization rules
- PostgreSQL as the primary database
- Auto-generated API documentation using Swagger

The backend is the primary focus of this assignment.

---

## 🛠️ Tech Stack

### Backend
- FastAPI
- SQLAlchemy (Async)
- PostgreSQL
- JWT Authentication
- FastAPI Users
- Pydantic

### Frontend
- React (Vite)
- Axios
- React Router

---

## ✨ Features

### Authentication & Authorization
- User registration and login with JWT
- Secure password hashing
- Role-based access control:
  - **User**: Can view and delete only their own tasks
  - **Admin**: Can view tasks of all users (read-only)

### Task Management
- Create tasks
- View own tasks
- Delete own tasks
- Admin can view all tasks across users

---

### API Documentation
- Swagger UI available at: /docs

---

## ▶️ How to Run the Project

### Backend

```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload 
```
- Backend runs at : http://127.0.0.1:8000
- Swagger UI :http://127.0.0.1:8000/docs

### Frontend
```bash
cd frontend
npm install
npm run dev
```
- frontend runs at : http://localhost:5173
---

## 👑 Admin Bootstrapping 
On a fresh database, an initial admin user is required.

During development, a temporary internal bootstrap endpoint was used once to promote a user to admin and was removed afterward to avoid any security backdoor.
This reflects real-world production initialization practices.

---
## 📈 Scalability & Future Improvements
- Modular backend structure allows future microservice separation
- PostgreSQL supports horizontal scaling and large datasets
- Docker and Docker Compose can be added for containerized deployments
- Redis can be introduced for caching
- Alembic migrations can be used for schema versioning
- CI/CD pipelines can be integrated for automated testing and deployment
