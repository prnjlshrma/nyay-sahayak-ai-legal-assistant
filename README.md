# ⚖️ Nyay Sahayak - AI Legal Assistant for India

![Python](https://img.shields.io/badge/Python-3.14-blue)
![Flask](https://img.shields.io/badge/Flask-3.0-green)
![SQLite](https://img.shields.io/badge/SQLite-Database-blue)
![Groq](https://img.shields.io/badge/Groq-AI-orange)
![License](https://img.shields.io/badge/Status-Under%20Development-yellow)

Nyay Sahayak is an AI-powered legal assistant built using **Flask**, **Groq AI**, and **SQLite**. It helps users understand Indian laws in simple language by providing legal information, rights, relevant laws, practical next steps, and emergency resources.

> **Disclaimer:** This project provides general legal information for educational purposes only. It is **not a substitute for professional legal advice**. For legal representation or case-specific guidance, users should consult a licensed advocate.

---

# ✨ Features

- 🤖 AI-powered legal assistant for Indian law
- ⚖️ Structured legal guidance in simple language
- 📚 Covers major legal categories
- 🚔 Emergency legal helpline information
- 💬 Modern chat interface
- 📝 Markdown formatted AI responses
- 📋 One-click copy response button
- 💾 SQLite database integration
- 🗂 Persistent chat architecture (currently under development)
- 📱 Responsive user interface

---

# 📸 Screenshots

### Home Page

screenshots/home.png

### Chat Page

screenshots/chat.png

---

# 🛠 Tech Stack

## Frontend

- HTML5
- CSS3
- Vanilla JavaScript

## Backend

- Python 3
- Flask
- SQLAlchemy
- Flask-Migrate

## Database

- SQLite

## AI

- Groq API
- Llama 3.3 70B Versatile

## Tools

- Git
- GitHub
- VS Code

---

# 📂 Project Structure

```
legal-assistant/
│
├── ai/
│   ├── client.py
│   └── prompts.py
│
├── data/
│   └── legal_data.py
│
├── models/
│   ├── __init__.py
│   ├── chat.py
│   └── message.py
│
├── services/
│   ├── __init__.py
│   └── chat_service.py
│
├── static/
│   ├── css/
│   ├── js/
│   └── images/
│
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── chat.html
│   └── 404.html
│
├── migrations/
│
├── database.py
├── config.py
├── app.py
├── requirements.txt
├── .env.example
└── README.md
```

---

# ⚙️ Installation

## 1. Clone the repository

```bash
git clone https://github.com/your-username/nyay-sahayak-ai-legal-assistant.git
```

```bash
cd nyay-sahayak-ai-legal-assistant
```

---

## 2. Create a virtual environment

Windows

```bash
python -m venv .venv
```

```bash
.venv\Scripts\activate
```

Mac/Linux

```bash
python3 -m venv .venv
```

```bash
source .venv/bin/activate
```

---

## 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Configure environment variables

Create a `.env` file.

Example:

```env
SECRET_KEY=your_secret_key

GROQ_API_KEY=your_groq_api_key

MODEL=llama-3.3-70b-versatile

DATABASE_URL=sqlite:///legal_assistant.db

DEBUG=True

MAX_HISTORY_TURNS=10

MAX_MESSAGE_LENGTH=4000
```

---

## 5. Initialize the database

```bash
flask db upgrade
```

---

## 6. Run the application

```bash
python app.py
```

Visit

```
http://127.0.0.1:5000
```

---

# 📚 Legal Categories

The assistant currently supports guidance on:

- Police & FIR
- Women's Safety
- Consumer Rights
- Tenant & Property
- Employment Law
- Cyber Crime
- Family Law
- Criminal Law Basics

---

# 🤖 How the AI Works

The AI is guided using a carefully designed system prompt that instructs it to:

- Explain legal concepts in simple language.
- Use the latest Indian legal framework (BNS, BNSS, BSA).
- Mention relevant legal sections whenever applicable.
- Suggest practical next steps.
- Recommend evidence or documents to collect.
- Provide emergency helplines when required.
- Encourage consulting a lawyer for high-risk situations.
- Refuse requests that promote illegal activities.

---

# 💾 Database

The project currently uses **SQLite** with SQLAlchemy ORM.

Current database structure:

```
Chat
│
└── Message
```

Each chat contains multiple messages using a one-to-many relationship.

---

# 🚀 Roadmap

Upcoming features include:

- User Authentication
- Chat History Sidebar
- Continue Previous Conversations
- Delete Chat
- Rename Chat
- Search Chats
- AI Generated Chat Titles
- PDF Export
- Bookmark Important Responses
- PostgreSQL Support
- Cloud Deployment

---

# 🧠 What I Learned

While building this project, I practiced:

- Flask application development
- REST API development
- SQLAlchemy ORM
- Database relationships
- AI API integration
- Prompt Engineering
- JavaScript Fetch API
- Frontend & Backend integration
- Environment variable management
- Project architecture using Service Layer
- Git & GitHub workflow

---

## 🚀 Live Demo

**Try Nyay Sahayak here:** [Nyay Sahayak - AI Legal Assistant](https://nyay-sahayak-ai-legal-assistant-5gjm.onrender.com/)

Nyay Sahayak is an AI-powered legal information assistant designed to help users understand general legal topics and access relevant information.

**Tech Stack:** Python · Flask · Groq API · SQLAlchemy · SQLite

**Source Code:** [GitHub Repository](https://github.com/prnjlshrma/nyay-sahayak-ai-legal-assistant)

---

# 📄 Disclaimer

Nyay Sahayak is an educational project intended to provide general legal information related to Indian law.

It is **not** a law firm and **does not provide legal advice**. Users should consult a qualified legal professional for advice regarding their specific circumstances.

---

# 👨‍💻 Author

**Pranjal Sharma**

B.Tech CSE (AI)

Python | Flask | AI | Full Stack Development

GitHub: https://github.com/prnjlshrma
