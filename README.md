[![Architecture diagram of darshk18/weather-ai](https://gitdiagram.com/darshk18/weather-ai/diagram.png)](https://gitdiagram.com/darshk18/weather-ai?utm_source=readme&utm_medium=picture)
[![Architecture diagram](https://gitdiagram.com/diagram-badge.svg)](https://gitdiagram.com/darshk18/weather-ai?utm_source=readme&utm_medium=badge)
# 🌤️ Weather AI Agent

An intelligent full-stack weather assistant powered by **LangChain**, **Google Gemini**, and **Flask**. The application uses a **ReAct (Reasoning + Acting) Agent** architecture to understand natural language queries, search the web when needed, and provide real-time weather information.

Built with a secure **Bring Your Own Key (BYOK)** approach, allowing users to manage their own API credentials while maintaining a lightweight and stateless backend.

---

## ✨ Features

- 🤖 **Intelligent ReAct Agent**
  - Powered by Google's Gemini model.
  - Performs reasoning and tool-based actions to answer user queries.

- 🌍 **Real-Time Weather Information**
  - Retrieves live weather data using WeatherStack API.
  - Supports weather queries for cities worldwide.

- 🔍 **Web Search Integration**
  - Uses DuckDuckGo Search for additional context when required.

- 🔐 **BYOK (Bring Your Own Key) Architecture**
  - Users provide their own API keys.
  - Keys are stored locally in the browser using `localStorage`.
  - No server-side credential storage.

- 🎨 **Modern User Interface**
  - Responsive glassmorphism-inspired design.
  - Interactive chat interface with real-time responses.

- 🚀 **Deployment Ready**
  - Configured for deployment on platforms such as Render using Gunicorn.

---

## 📂 Project Structure

```text
weather-agent-web/
├── templates/
│   └── index.html          # Modern frontend dashboard & chat interface
├── .gitignore
├── app.py                  # Flask backend with Gemini ReAct Agent
├── requirements.txt        # Production dependencies
└── Procfile                # Render / Gunicorn deployment config
```

---

## 🔑 API Keys Required

### 1. Google Gemini API Key (Required)

Generate your API key from:

https://aistudio.google.com/app/apikey

This key powers the LangChain ReAct Agent and enables AI reasoning capabilities.

### 2. WeatherStack API Key (Optional but Recommended)

Get your API key from:

https://weatherstack.com/signup/free

The free tier is sufficient for retrieving live weather data.

---

## 🚀 Local Installation & Setup

### 1. Clone the Repository

```bash
git clone <repository-url>
cd weather-agent-web
```

Or simply download and extract the project files.

---

### 2. Create a Virtual Environment

#### Windows

```bash
python -m venv project_env
project_env\Scripts\activate
```

#### macOS / Linux

```bash
python -m venv project_env
source project_env/bin/activate
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Run the Application

```bash
python app.py
```

---

### 5. Open in Browser

Visit:

```text
http://127.0.0.1:5000
```

The API Key configuration modal will appear automatically.

1. Enter your Gemini API Key.
2. Enter your WeatherStack API Key (optional).
3. Click **Save & Launch Agent**.
4. Start chatting with the Weather AI Agent.

---

## 🛠️ Tech Stack

### Backend
- Python
- Flask
- Flask-CORS

### AI & Orchestration
- LangChain
- Google Gemini (Google Generative AI)

### External Tools
- DuckDuckGo Search
- WeatherStack API

### Frontend
- HTML5
- Tailwind CSS
- Vanilla JavaScript

---

## 🌐 Deployment

This project includes a `Procfile` and is ready for deployment on:

- Render
- Railway
- Heroku (with minor configuration)
- Any platform supporting Python and Gunicorn

Example Procfile:

```text
web: gunicorn app:app
```

---

## 📜 License

This project is available for educational and personal use.

---

## 👨‍💻 Author

**Darshan Kedare**



⭐ If you found this project useful, consider giving the repository a star on GitHub.
