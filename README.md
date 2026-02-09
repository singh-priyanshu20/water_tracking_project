# 💧 AI Powered Water Tracker

> A modern, industry-level water tracking application built with **FastAPI**, **Streamlit**, and **Docker**, featuring an AI assistant for personalized hydration advice.

![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)
![Docker](https://img.shields.io/badge/Docker-Enabled-2496ED.svg)
![Streamlit](https://img.shields.io/badge/Frontend-Streamlit-FF4B4B.svg)
![FastAPI](https://img.shields.io/badge/Backend-FastAPI-009688.svg)

---

## 🚀 Features

- **📊 Interactive Dashboard:** Track daily water intake via a clean Streamlit UI.
- **🤖 AI Assistant:** Get personalized hydration feedback powered by GPT-4 (via LangChain).
- **🐳 Dockerized:** Fully containerized for consistent deployment across any environment.
- **⚡ High Performance:** Built on FastAPI for a robust and fast backend.
- **📈 Data History:** Visualize your hydration trends over time (SQLite/PostgreSQL ready).

---

## 🛠️ Tech Stack

- **Frontend:** Streamlit
- **Backend:** FastAPI
- **Database:** SQLite (Default) / PostgreSQL (Ready)
- **AI Integration:** LangChain + OpenAI GPT-4
- **DevOps:** Docker & Docker Compose

---

## 🏃‍♂️ Quick Start

### Prerequisites
- [Docker Desktop](https://www.docker.com/products/docker-desktop/) installed and running.
- An [OpenAI API Key](https://platform.openai.com/).

### Installation

1. **Clone the repository** (skip if you already have the files):
   ```bash
   git clone https://github.com/yourusername/water-tracker.git
   cd water-tracker
   ```

2. **Set up Environment Variables:**
   Create a `.env` file in the root directory:
   ```env
   OPENAI_API_KEY=sk-your-openai-api-key-here
   ```

3. **Run with Docker:**
   Launch the entire application with one command:
   ```bash
   docker compose up --build
   ```

4. **Access the App:**
   Open your browser and visit:
   👉 **[http://localhost:8501](http://localhost:8501)**

---

## 📂 Project Structure

```text
Water_Tracking_Project/
├── src/
│   ├── agent.py       # AI logic (LangChain)
│   ├── api.py         # FastAPI backend
│   ├── database.py    # Database interactions
│   └── logger.py      # Logging configuration
├── dashboard.py       # Streamlit Frontend
├── Dockerfile         # Docker build instructions
├── docker-compose.yml # Service orchestration
├── requirements.txt   # Python dependencies
└── .env               # API Keys (Not shared)
```

---

## 🐛 Troubleshooting

**"Streamlit is running but I can't access it!"**
- If you are on Windows, make sure to use `http://localhost:8501`, NOT `http://0.0.0.0:8501`.

**"Docker API Error / 500 Error"**
- Restart Docker Desktop. This solves 90% of issues on Windows.

---

## 🔮 Future Roadmap

- [ ] **PostgreSQL Migration:** Switch fully to the enterprise database.
- [ ] **Authentication:** Add User Login/Signup with JWT.
- [ ] **Mobile App:** Build a React Native version.
- [ ] **Notifications:** Add hydration reminders.

---

Made with 💙 by Priyanshu Singh
