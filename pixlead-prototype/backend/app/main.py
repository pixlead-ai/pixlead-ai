from fastapi import FastAPI, HTTPException, Depends, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
import random
import os
import csv
import io

from .auth import login, LoginRequest, get_current_user
from .ai_service import ai_service

# Optional database import
try:
    from .database import init_db
    DATABASE_AVAILABLE = True
except ImportError:
    DATABASE_AVAILABLE = False
    def init_db():
        pass

app = FastAPI(title="PixLead AI", version="1.3.0")

# CORS - Allow all origins
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
    expose_headers=["*"],
)

@app.on_event("startup")
def startup():
    # Initialize database tables
    try:
        init_db()
        print("Database initialized")
    except Exception as e:
        print(f"Database init skipped (using in-memory): {e}")

# ==================== Models ====================
class Lead(BaseModel):
    id: int
    company: str
    contact_name: str
    title: Optional[str] = None
    email: Optional[str] = None
    linkedin: Optional[str] = None
    status: str = "New"
    score: int = 0
    research_summary: Optional[str] = None
    personalized_email: Optional[str] = None
    created_at: datetime = datetime.now()

class AgentLog(BaseModel):
    agent: str
    action: str
    timestamp: datetime = datetime.now()
    details: Optional[str] = None

# ==================== In-Memory DB ====================
leads_db: List[Lead] = [
    Lead(
        id=1,
        company="AKD Group",
        contact_name="Ahmed Khan",
        title="Director of Projects",
        status="Email Sent",
        score=92,
        research_summary="AKD is developing a large mixed-use waterfront project in Karachi. Actively seeking high-quality visualization partners.",
        personalized_email="Hi Ahmed,\n\nI noticed AKD Group’s recent waterfront project announcement. At Pixarch we have helped similar developers create high-impact visualization materials...\n\nWould you be open to a quick call this week?"
    ),
    Lead(
        id=2,
        company="DHA Lahore",
        contact_name="Sarah Malik",
        title="Marketing Manager",
        status="Research Done",
        score=87,
        research_summary="DHA Lahore is expanding residential sectors. Looking for premium visualization for upcoming launches."
    ),
    Lead(
        id=3,
        company="Emaar Properties",
        contact_name="Omar Al Farsi",
        title="Development Manager",
        status="Reply Received",
        score=95,
        research_summary="Emaar is actively developing multiple projects in UAE. High potential for visualization partnership."
    ),
    Lead(
        id=4,
        company="Bahria Town",
        contact_name="Hassan Raza",
        title="Project Director",
        status="Meeting Booked",
        score=89
    ),
]

agent_logs: List[AgentLog] = []

from .email_service import email_service

# ==================== Endpoints ====================
@app.post("/login")
def login_endpoint(request: LoginRequest):
    return login(request)

@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "version": "1.3.0",
        "database": "connected" if os.getenv("DATABASE_URL") else "in-memory",
        "ai_enabled": bool(os.getenv("LLM_API_KEY"))
    }

@app.get("/me")
def get_me(current_user: dict = Depends(get_current_user)):
    return current_user

@app.get("/leads", response_model=List[Lead])
def get_leads():
    return leads_db

@app.get("/leads/{lead_id}", response_model=Lead)
def get_lead(lead_id: int):
    for lead in leads_db:
        if lead.id == lead_id:
            return lead
    raise HTTPException(status_code=404, detail="Lead not found")

@app.get("/stats")
def get_stats():
    return {
        "today_leads": len([l for l in leads_db if l.created_at.date() == datetime.now().date()]),
        "total_leads": len(leads_db),
        "emails_sent": len([l for l in leads_db if l.status in ["Email Sent", "Reply Received", "Meeting Booked"]]),
        "replies": len([l for l in leads_db if l.status == "Reply Received"]),
        "meetings_booked": len([l for l in leads_db if l.status == "Meeting Booked"]),
        "agents_active": True
    }

@app.post("/leads/import")
async def import_leads(file: UploadFile = File(...)):
    """Import leads from CSV file (Apollo export)"""
    if not file.filename.endswith('.csv'):
        raise HTTPException(status_code=400, detail="Only CSV files allowed")
    
    content = await file.read()
    decoded = content.decode('utf-8')
    reader = csv.DictReader(io.StringIO(decoded))
    
    imported = 0
    for row in reader:
        # Map common Apollo CSV columns
        company = row.get('Company') or row.get('company') or row.get('Organization') or "Unknown"
        name = row.get('Name') or row.get('First Name', '') + ' ' + row.get('Last Name', '') or row.get('contact_name') or "Unknown"
        title = row.get('Title') or row.get('title') or row.get('Job Title')
        email = row.get('Email') or row.get('email')
        linkedin = row.get('LinkedIn') or row.get('linkedin') or row.get('LinkedIn URL')
        
        new_id = max([l.id for l in leads_db], default=0) + 1
        leads_db.append(Lead(
            id=new_id,
            company=company.strip(),
            contact_name=name.strip(),
            title=title,
            email=email,
            linkedin=linkedin,
            status="New",
            score=random.randint(60, 95)
        ))
        imported += 1
    
    agent_logs.append(AgentLog(agent="Import", action=f"Imported {imported} leads from CSV"))
    return {"message": f"Imported {imported} leads", "total_leads": len(leads_db)}

@app.post("/leads/{lead_id}/send-email")
def send_lead_email(lead_id: int):
    """Send personalized email to a lead"""
    for lead in leads_db:
        if lead.id == lead_id:
            if not lead.email:
                raise HTTPException(status_code=400, detail="Lead has no email")
            if not lead.personalized_email:
                lead.personalized_email = generate_personalized_email(lead)
            
            success = email_service.send_email(
                to_email=lead.email,
                subject=f"Visualization Partnership - {lead.company}",
                body=lead.personalized_email
            )
            
            if success:
                lead.status = "Email Sent"
                agent_logs.append(AgentLog(agent="Outreach", action=f"Email sent to {lead.company}"))
                return {"status": "sent", "to": lead.email}
            else:
                raise HTTPException(status_code=500, detail="Failed to send email")
    raise HTTPException(status_code=404, detail="Lead not found")

@app.get("/agents/status")
def agents_status():
    return {
        "lead_generation": {"status": "idle", "last_run": "2 hours ago"},
        "research_personalization": {"status": "idle"},
        "outreach": {"status": "automatic", "mode": "auto-send"},
        "meeting_booking": {"status": "standby"}
    }

@app.post("/agents/run-lead-generation")
def run_lead_generation():
    # Simulate generating new leads
    new_count = random.randint(8, 15)
    agent_logs.append(AgentLog(agent="Lead Generation", action=f"Generated {new_count} new leads"))
    return {"status": "success", "new_leads_generated": new_count}

def generate_research_summary(company: str, contact: str) -> str:
    return ai_service.generate_research_summary(company, contact)

def generate_personalized_email(lead: Lead) -> str:
    return ai_service.generate_personalized_email(
        lead.company, 
        lead.contact_name, 
        lead.research_summary or ""
    )

@app.post("/agents/process-lead/{lead_id}")
def process_lead(lead_id: int):
    for lead in leads_db:
        if lead.id == lead_id:
            if lead.status in ["New", "Research Done"]:
                lead.status = "Research Done"
                lead.research_summary = generate_research_summary(lead.company, lead.contact_name)
                lead.score = random.randint(82, 97)
                
                # Auto generate email
                lead.personalized_email = generate_personalized_email(lead)
                lead.status = "Email Ready"
                
            agent_logs.append(AgentLog(
                agent="Research & Outreach", 
                action=f"Processed {lead.company}", 
                details=f"Score: {lead.score} | Status: {lead.status}"
            ))
            return {"status": "success", "lead": lead}
    raise HTTPException(status_code=404, detail="Lead not found")

@app.get("/agents/logs")
def get_agent_logs():
    return agent_logs[-20:]  # last 20 logs
