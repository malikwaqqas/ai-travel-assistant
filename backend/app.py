from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sqlalchemy import text 
from models import SessionLocal, TravelPlan
import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3001", "http://127.0.0.1:3001", "http://localhost:5500"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Groq client
groq_client = Groq(api_key=os.getenv("GROQ_API_KEY"))

class TravelRequest(BaseModel):
    destination: str
    day: str

class SaveRequest(BaseModel):
    destination: str
    day: str
    itinerary: str

@app.get("/")
async def root():
    return {"message": "AI Travel Assistant API is running!"}

@app.get("/health")
async def health_check():
    try:
        db = SessionLocal()
        db.execute(text("SELECT 1"))  # ✅ Wrap with text()
        db.close()
        return {"status": "healthy", "database": "connected"}
    except Exception as e:
        return {"status": "unhealthy", "database": str(e)}

@app.post("/generate-itinerary")
async def generate_itinerary(request: TravelRequest):
    try:
        prompt = f"""Create a simple travel itinerary for {request.destination} on {request.day}.
        Include 3-4 main activities with brief descriptions. 
        Format as a simple list with times."""
        
        chat_completion = groq_client.chat.completions.create(
            messages=[
                {"role": "system", "content": "You are a helpful travel assistant."},
                {"role": "user", "content": prompt}
            ],
            model="llama3-70b-8192",
            temperature=0.7,
            max_tokens=500
        )
        
        itinerary = chat_completion.choices[0].message.content
        return {"itinerary": itinerary}
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/save-itinerary")
async def save_itinerary(request: SaveRequest):
    try:
        db = SessionLocal()
        travel_plan = TravelPlan(
            destination=request.destination,
            day=request.day,
            itinerary=request.itinerary
        )
        db.add(travel_plan)
        db.commit()
        db.refresh(travel_plan)
        db.close()
        
        return {"message": "Itinerary saved successfully", "id": travel_plan.id}
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/itineraries")
async def get_itineraries():
    try:
        db = SessionLocal()
        plans = db.query(TravelPlan).order_by(TravelPlan.created_at.desc()).all()
        db.close()
        
        return [{"id": p.id, "destination": p.destination, "day": p.day, "itinerary": p.itinerary} for p in plans]
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))