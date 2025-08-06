# Backend - AI Travel Assistant API

## Overview
FastAPI backend providing RESTful endpoints for AI-powered travel itinerary generation.

## Setup
```bash
pip install -r requirements.txt
uvicorn app:app --reload

API Documentation
Visit http://localhost:8000/docs for interactive Swagger documentation.
EOF
Create .env.example
cat > .env.example << 'EOF'
DATABASE_URL=postgresql://username:password@localhost:5432/travel_db
GROQ_API_KEY=your_groq_api_key_here
EOF
