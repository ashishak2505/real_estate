from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Allow frontend requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # later restrict to your domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Data model
class Lead(BaseModel):
    name: str
    phone: str
    property: str

# API route
@app.post("/lead")
def capture_lead(lead: Lead):
    print("New Lead Received:")
    print(lead.name, lead.phone, lead.property)

    # 👉 Later: save to DB / send WhatsApp / Google Sheets
    return {"message": "Lead captured successfully"}

@app.get("/")
def home():
    return {"message": "Real Estate API is Live 🚀"}

import uvicorn

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=10000)