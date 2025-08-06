# 🤖 AI Travel Assistant

A simple yet powerful AI-powered travel planning application built with FastAPI backend and vanilla JavaScript frontend.

## 🌟 Features

- **AI-Powered Itineraries**: Generate personalized travel plans using Groq API
- **PostgreSQL Storage**: Save and retrieve travel plans with timestamps
- **Responsive Design**: Clean, modern UI that works on all devices
- **RESTful API**: Clean backend architecture with FastAPI

## 🛠️ Tech Stack

### Backend
- **FastAPI** - Modern, fast web framework for APIs
- **PostgreSQL** - Robust relational database
- **SQLAlchemy** - SQL toolkit and ORM
- **Groq API** - AI model for itinerary generation

### Frontend
- **Vanilla JavaScript** - No frameworks, pure performance
- **Responsive CSS** - Mobile-first design
- **Fetch API** - Modern browser API for HTTP requests

## 🚀 Quick Start

### Prerequisites
- Python 3.11+
- PostgreSQL 15+
- Groq API Key

### Backend Setup
```bash
cd backend
pip install -r requirements.txt
cp .env.example .env
# Edit .env with your credentials
uvicorn app:app --reload --host 0.0.0.0 --port 8000

### Backend Setup
cd frontend
python -m http.server 3001
# Open http://localhost:3001


Environment Variables
# .env
DATABASE_URL=postgresql://username:password@localhost:5432/travel_db
GROQ_API_KEY=your_groq_api_key_here


📡 API Endpoints
| Method | Endpoint              | Description                  |
| ------ | --------------------- | ---------------------------- |
| GET    | `/health`             | Health check with DB status  |
| POST   | `/generate-itinerary` | Generate AI travel itinerary |
| POST   | `/save-itinerary`     | Save itinerary to database   |
| GET    | `/itineraries`        | Get all saved itineraries    |


🗄️ Database Schema

CREATE TABLE travel_plans (
    id SERIAL PRIMARY KEY,
    destination VARCHAR(255) NOT NULL,
    day DATE NOT NULL,
    itinerary TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

![alt text](AI_Travel_Assistant.png)


🤝 Contributing
Fork the repository
Create your feature branch (git checkout -b feature/amazing-feature)
Commit your changes (git commit -m 'Add some amazing feature')
Push to the branch (git push origin feature/amazing-feature)
Open a Pull Request
