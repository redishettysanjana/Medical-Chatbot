# 🩺 Medical Chatbot

A web-based AI Medical Chatbot that allows users to interact with an AI assistant and get responses to general medical and health-related questions.

The application is built using Django and integrates the Google Gemini API to generate conversational responses. It also includes user registration, login, logout, and an admin interface for managing users.

## 🌐 Live Demo

**Live Website:**  
https://medical-chatbot-zwl7.onrender.com

---

## 📌 Project Overview

The Medical Chatbot is designed to provide users with quick and accessible information related to common medical and health questions.

Users can create an account, log in to the application, and interact with the chatbot by entering their questions. The chatbot processes the question using the Gemini API and generates a natural-language response.

The project also includes an administrator module for managing registered users.

---

## ✨ Features

- 👤 User Registration
- 🔐 User Login and Logout
- 💬 AI-powered medical chatbot
- 🤖 Google Gemini API integration
- 🧑‍💼 Admin login
- 👥 User management through the admin module
- 🚫 Activate, block, and unblock users
- 🗑️ Delete registered users
- 🌐 Deployed as a live web application
- 📱 Simple and user-friendly interface

---

## 🛠️ Technologies Used

### Frontend
- HTML
- CSS
- JavaScript

### Backend
- Python
- Django

### AI
- Google Gemini API
- Google GenAI SDK

### Database
- SQLite

### Deployment
- Render

### Other Tools
- Git
- GitHub
- VS Code
- Python-dotenv

---

## 🏗️ Project Structure

```text
medicalchatbot/
│
├── manage.py
├── requirements.txt
│
├── medicalchatbot/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── users/
│   ├── views.py
│   ├── models.py
│   ├── urls.py
│   └── utility/
│       └── llm_setup.py
│
├── templates/
│   ├── login/
│   ├── signup/
│   ├── chatbot/
│   └── admins/
│
├── static/
│
├── .env
└── README.md


## 💻 **Installation and Setup**

```bash
git clone https://github.com/redishettysanjana/medicalchatbot.git
cd medicalchatbot
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver

## 📸 **Screenshots**

### Homepage
![Homepage](screenshots/Homepage.png)

### Signup Page
![Signup Page](screenshots/Signup_Page.png)

### Login Page
![Login Page](screenshots/Login_Page.png)

### Chatbot
![Chatbot](screenshots/Chatbot.png)

### Admin Login
![Admin Login](screenshots/Admin_Login.png)

### Admin Dashboard
![Admin Dashboard](screenshots/Admin_Dashboard.png)
