# Smart Expense Tracker

## Project Overview

Smart Expense Tracker is a small full-stack software product that allows users to manage their daily expenses securely.
Users can register, log in, and perform CRUD operations (Create, Read, Update, Delete) on their expenses through a clean and simple dashboard.

The system uses JWT authentication to ensure secure access and allows each user to manage their own expense data.

---

## Problem Statement

Managing daily expenses manually is difficult and unorganized.
This project provides a simple digital solution where users can track their expenses in one place and update them anytime.

---

## Solution

The Smart Expense Tracker provides:

* Secure user authentication
* Personal expense management
* Dashboard to view all expenses
* Add, update, and delete expenses
* Protected routes
* Clean UI
* REST API backend

---

## Tech Stack

### Backend

* Python
* Flask
* Flask-JWT-Extended
* Flask-SQLAlchemy
* Flask-CORS
* SQLite

### Frontend

* React
* Vite
* Axios
* React Router

### Database

* SQLite (Relational Database)

---

## Project Structure

smart-expense-tracker/

backend/
app/
models/
user.py
expense.py

routes/
auth_routes.py
expense_routes.py

**init**.py
config.py
run.py
venv/

frontend/
src/
api/
axios.js

components/
Navbar.jsx
ProtectedRoute.jsx

pages/
Signup.jsx
Login.jsx
Dashboard.jsx

styles/
main.css

App.jsx
main.jsx

.gitignore
README.md

---

## System Architecture

Frontend (React)

↓

Axios API Calls

↓

Flask Backend

↓

JWT Authentication

↓

SQLite Database

---

## Features

### Authentication

* User Signup
* User Login
* JWT Token Generation
* Secure API Access
* Protected Dashboard
* Logout

---

### Expense Management

* Add Expense
* View Expenses
* Update Expense
* Delete Expense
* User-specific data

---

## API Endpoints

### Auth APIs

Signup

POST /auth/signup

Login

POST /auth/login

---

### Expense APIs

Add Expense

POST /expenses/

Get Expenses

GET /expenses/

Update Expense

PUT /expenses/<id>

Delete Expense

DELETE /expenses/<id>

---

## Installation & Setup

### Backend Setup

Go to backend folder

cd backend

Create virtual environment

python3 -m venv venv

Activate environment

source venv/bin/activate

Install dependencies

pip install flask flask-jwt-extended flask-sqlalchemy flask-cors python-dotenv

Run server

python run.py

Backend runs on:

http://127.0.0.1:5000

---

### Frontend Setup

Go to frontend folder

cd frontend

Install dependencies

npm install

Run project

npm run dev

Frontend runs on:

http://localhost:5173

---

## Authentication Flow

User Signup

↓

User Login

↓

JWT Token Generated

↓

Token Stored in LocalStorage

↓

Protected Dashboard

↓

Expense APIs Access

---

## Key Technical Decisions

### Flask Blueprint

Used blueprint to organize routes and maintain clean backend structure.

### JWT Authentication

Used Flask-JWT-Extended to secure APIs and protect user data.

### SQLite Database

Used relational database to store users and expenses.

### Axios API Instance

Centralized API calls and handled token automatically.

### Protected Routes

Dashboard is only accessible after login.

---

## AI Usage

AI tools were used for:

* Backend structure design
* React component planning
* JWT authentication implementation
* Debugging errors
* UI improvement
* Code optimization
* Project documentation

AI helped in faster development and structured implementation.

---

## Risks & Limitations

* SQLite is not suitable for large production systems
* No advanced analytics
* No charts or reports
* No cloud deployment
* No pagination in expense list

---

## Future Improvements

* Expense charts
* Monthly summary
* Category insights
* Export to CSV
* Email notifications
* PostgreSQL database
* Docker deployment
* Cloud hosting

---

## Walkthrough Plan (10–15 minutes)

1. Project overview
2. Problem statement
3. Tech stack
4. Backend structure
5. JWT authentication
6. Expense CRUD APIs
7. Frontend structure
8. Dashboard
9. Protected routes
10. Future improvements

---

## Author

Vidyasagar Sharma
