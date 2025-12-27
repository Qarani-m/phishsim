"""
PhishSim Backend - Complete API with RAG Integration
"""

from dotenv import load_dotenv
load_dotenv()

from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import RedirectResponse
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
import uuid
from datetime import datetime

from rag_engine import RAGEngine
from database import Database
from email_templates import EmailTemplateService
from tracking_service import TrackingService, calculate_awareness_score
from ai_service import AIService

app = FastAPI(title="PhishSim - RAG-Powered Phishing Simulator")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

# Global instances
db = Database()
rag = RAGEngine()
email_service = EmailTemplateService()
tracking_service = TrackingService()
ai_service = None  # Will be initialized after RAG

# Pydantic Models
class UserRegistration(BaseModel):
    email: str
    name: str
    role: Optional[str] = "general"

class CampaignCreate(BaseModel):
    template_name: str
    user_id: str
    difficulty: Optional[str] = "medium"

class CredentialSubmit(BaseModel):
    session_id: str
    user_id: str
    campaign_id: str

class TrainingStart(BaseModel):
    session_id: str
    user_id: str
    campaign_id: str

class TrainingChat(BaseModel):
    training_session_id: str
    message: str

class TrainingComplete(BaseModel):
    training_session_id: str

class SimulationSubmit(BaseModel):
    user_id: str
    scenario_id: str
    is_phishing_identified: bool
    identified_indicators: List[str]
    time_taken_seconds: int
    confidence_level: int


# Health Check
@app.get("/health")
def health():
    return {
        "status": "healthy",
        "rag": rag.check_status(),
        "db": db.check_connection(),
        "timestamp": datetime.now().isoformat()
    }


# User Registration
@app.post("/api/users/register")
def register(user: UserRegistration):
    user_id = str(uuid.uuid4())
    db.create_user(user_id, user.email, user.name)
    
    # Initialize analytics
    db.update_user_analytics(user_id, {
        "total_campaigns": 0,
        "clicks": 0,
        "credential_entries": 0,
        "reports": 0,
        "average_score": 0
    })
    
    return {"user_id": user_id, "email": user.email, "name": user.name}


# Campaign Management
@app.post("/api/campaigns/create")
def create_campaign(campaign: CampaignCreate):
    """Create a new phishing campaign with tracking link"""
    
    # Generate campaign_id explicitly
    campaign_id = str(uuid.uuid4())

    # Generate tracking token
    tracking_token = tracking_service.generate_token(
        campaign.user_id,
        campaign_id
    )
    
    # Generate campaign from template
    campaign_data = email_service.generate_campaign(
        template_name=campaign.template_name,
        tracking_token=tracking_token,
        tracking_domain="localhost:8000",  # Change in production
        campaign_id=campaign_id
    )
    
    # Save to database
    db.create_campaign(campaign_data)
    
    # Log event
    tracking_service.log_event(
        db,
        campaign.user_id,
        campaign_data['campaign_id'],
        "email_sent"
    )
    
    return campaign_data


@app.get("/api/campaigns")
def list_campaigns():
    """List all campaigns"""
    return db.list_campaigns()


@app.get("/api/campaigns/{campaign_id}")
def get_campaign(campaign_id: str):
    """Get campaign details"""
    campaign = db.get_campaign(campaign_id)
    if not campaign:
        raise HTTPException(status_code=404, detail="Campaign not found")
    return campaign


# Link Tracking
@app.get("/track/{token}")
def track_link(token: str, request: Request):
    """Track phishing link click and redirect to fake login"""
    
    # Decode token
    decoded = tracking_service.decode_token(token)
    if not decoded:
        raise HTTPException(status_code=400, detail="Invalid tracking token")
    
    user_id = decoded['user_id']
    campaign_id = decoded['campaign_id']
    
    # Create session for training
    session_id = tracking_service.create_session_id()
    
    # Log click event
    tracking_service.log_event(
        db,
        user_id,
        campaign_id,
        "link_clicked",
        session_id=session_id,
        ip_address=request.client.host if request.client else "",
        user_agent=request.headers.get("user-agent", "")
    )
    
    # Update analytics
    analytics = db.get_user_analytics(user_id)
    if analytics:
        db.update_user_analytics(user_id, {
            "clicks": analytics.get('clicks', 0) + 1
        })
    
    # Redirect to fake login page (frontend will handle this)
    frontend_url = f"http://localhost:3000/fake-login?session_id={session_id}&campaign_id={campaign_id}&user_id={user_id}"
    return RedirectResponse(url=frontend_url)


# Credential Capture
@app.post("/api/phish/submit-creds")
def submit_credentials(data: CredentialSubmit):
    """Log credential entry (simulation only - no actual credentials stored)"""
    
    # Log event
    tracking_service.log_event(
        db,
        data.user_id,
        data.campaign_id,
        "credentials_entered",
        session_id=data.session_id
    )
    
    # Update analytics
    analytics = db.get_user_analytics(data.user_id)
    if analytics:
        db.update_user_analytics(data.user_id, {
            "credential_entries": analytics.get('credential_entries', 0) + 1
        })
    
    return {
        "status": "logged",
        "session_id": data.session_id,
        "message": "Proceed to training"
    }


# Training Session Start
@app.post("/api/training/start")
def start_training(data: TrainingStart):
    """Start RAG-powered training session"""
    print(f"DEBUG: Starting training for campaign_id: {data.campaign_id}")
    
    # Get campaign details
    campaign = db.get_campaign(data.campaign_id)
    
    # If campaign not found, try to get it as a scenario
    if not campaign:
        scenario = db.get_scenario(data.campaign_id)
        if scenario:

            # Convert scenario to campaign format
            campaign = {
                "campaign_id": scenario['scenario_id'],
                "email_subject": scenario.get('email_subject', ''),
                "email_body": scenario.get('email_body', ''),
                "sender_email": scenario.get('sender_email', ''),
                "phishing_type": scenario.get('scenario_type', ''),
                "indicators": scenario.get('indicators', [])
            }
        else:
            raise HTTPException(status_code=404, detail=f"Campaign or scenario not found: {data.campaign_id}")
    
    # Get user
    user = db.get_user(data.user_id)
    user_role = user.get('role', 'general') if user else 'general'
    
    # Determine user action from events
    events = db.get_user_events(data.user_id, data.campaign_id)
    user_action = "clicked_link"
    if any(e.get('event_type') == 'credentials_entered' for e in events):
        user_action = "entered_credentials"
    # Generate initial AI feedback
    initial_feedback = ai_service.generate_initial_feedback(
        scenario=campaign,
        user_action=user_action,
        user_role=user_role
    )
    
    # Create training session
    session_data = {
        "session_id": data.session_id,
        "user_id": data.user_id,
        "campaign_id": data.campaign_id,
        "messages": [
            {
                "role": "assistant",
                "content": initial_feedback['feedback_text'],
                "rag_sources": initial_feedback['rag_sources'],
                "timestamp": datetime.now().isoformat()
            }
        ],
        "rag_sources": initial_feedback['rag_sources']
    }
    
    db.create_training_session(session_data)
    
    return {
        "training_session_id": data.session_id,
        "initial_feedback": initial_feedback['feedback_text'],
        "rag_sources": initial_feedback['rag_sources']
    }



# Training Chat
@app.post("/api/training/chat")
def training_chat(data: TrainingChat):
    """Handle user questions during training with RAG"""
    
    # Get training session
    session = db.get_training_session(data.training_session_id)
    if not session:
        raise HTTPException(status_code=404, detail="Training session not found")
    
    # Get campaign
    campaign = db.get_campaign(session['campaign_id'])
    
    # Get user
    user = db.get_user(session['user_id'])
    user_role = user.get('role', 'general') if user else 'general'
    
    # Generate AI response
    ai_response = ai_service.generate_chat_response(
        training_session_id=data.training_session_id,
        user_message=data.message,
        scenario=campaign,
        chat_history=session['messages'],
        user_role=user_role
    )
    
    # Update session with new messages
    messages = session['messages']
    messages.append({
        "role": "user",
        "content": data.message,
        "timestamp": datetime.now().isoformat()
    })
    messages.append({
        "role": "assistant",
        "content": ai_response['response'],
        "rag_sources": ai_response['rag_sources'],
        "timestamp": datetime.now().isoformat()
    })
    
    # Update session
    db.update_training_session(data.training_session_id, {
        "messages": messages,
        "questions_asked": session.get('questions_asked', 0) + 1
    })
    
    return {
        "response": ai_response['response'],
        "rag_sources": ai_response['rag_sources']
    }


# Training Complete
@app.post("/api/training/complete")
def complete_training(data: TrainingComplete):
    """Complete training and calculate awareness score"""
    
    # Get training session
    session = db.get_training_session(data.training_session_id)
    if not session:
        raise HTTPException(status_code=404, detail="Training session not found")
    
    # Get user events for this campaign
    events_list = db.get_user_events(session['user_id'], session['campaign_id'])
    
    # Build events dict
    events = {}
    for event in events_list:
        events[event['event_type']] = True
    
    # Calculate time spent
    # Handle both datetime objects (Postgres) and ISO strings (SQLite)
    started_at = session['started_at']
    if isinstance(started_at, str):
        started_at = datetime.fromisoformat(started_at)
    time_spent = int((datetime.now() - started_at).total_seconds())
    
    # Training data
    training_data = {
        "completed": True,
        "questions_asked": session.get('questions_asked', 0),
        "time_spent_seconds": time_spent
    }
    
    # Calculate score
    score_data = calculate_awareness_score(events, training_data)
    
    # Update session
    db.update_training_session(data.training_session_id, {
        "completed_at": datetime.now().isoformat(),
        "awareness_score": score_data['score'],
        "time_spent_seconds": time_spent
    })
    
    # Update analytics
    analytics = db.get_user_analytics(session['user_id'])
    if analytics:
        total = analytics.get('total_campaigns', 0) + 1
        current_avg = analytics.get('average_score', 0)
        new_avg = ((current_avg * (total - 1)) + score_data['score']) / total
        
        db.update_user_analytics(session['user_id'], {
            "total_campaigns": total,
            "average_score": round(new_avg, 2),
            "last_trained_at": datetime.now().isoformat()
        })
    
    return score_data


# Analytics
@app.get("/api/analytics/{user_id}")
def get_analytics(user_id: str):
    """Get user analytics"""
    analytics = db.get_user_analytics(user_id)
    if not analytics:
        return {
            "total_campaigns": 0,
            "clicks": 0,
            "credential_entries": 0,
            "reports": 0,
            "average_score": 0
        }
    return analytics


@app.get("/api/users/{user_id}/statistics")
def get_user_statistics(user_id: str):
    """Get complete user statistics including recent performance"""
    return db.get_user_statistics(user_id)


@app.get("/api/users/{user_id}/events")
def get_user_events(user_id: str):
    """Get user phishing events"""
    return db.get_user_events(user_id)


# Template Listing
@app.get("/api/templates")
def list_templates():
    """List available email templates"""
    return email_service.list_templates()


# Simulation Submission (for home page simulations)
@app.post("/api/simulate/submit")
def submit_simulation(data: SimulationSubmit):
    """Submit simulation response and get AI-powered feedback"""

    # Get campaign details
    campaign = db.get_campaign(data.scenario_id)
    if not campaign:
        raise HTTPException(status_code=404, detail="Scenario not found")

    # Get user details
    user = db.get_user(data.user_id)
    user_role = user.get('role', 'general') if user else 'general'

    # Calculate score with breakdown
    score = 0
    breakdown = []

    # Parse actual indicators
    actual_indicators = campaign.get('indicators', [])
    if isinstance(actual_indicators, str):
        import json
        actual_indicators = json.loads(actual_indicators)

    # Main identification scoring (60 points possible)
    if data.is_phishing_identified:
        score += 60
        breakdown.append({"action": "Correctly identified as phishing", "points": 60})
    else:
        score += 10  # Small base score for attempting
        breakdown.append({"action": "Failed to identify phishing", "points": 10})

    # Indicator identification (25 points possible - 5 per indicator, max 5 indicators)
    matched_indicators = [i for i in data.identified_indicators if i in str(actual_indicators)]
    missed_indicators = [i for i in actual_indicators if i not in data.identified_indicators]

    indicator_points = min(len(matched_indicators) * 5, 25)
    score += indicator_points
    if indicator_points > 0:
        breakdown.append({"action": f"Identified {len(matched_indicators)} phishing indicators", "points": indicator_points})

    # Time bonus (10 points possible)
    time_points = 0
    if data.time_taken_seconds < 60:
        time_points = 10
        breakdown.append({"action": "Quick response (< 1 min)", "points": 10})
    elif data.time_taken_seconds < 120:
        time_points = 5
        breakdown.append({"action": "Good response time (< 2 min)", "points": 5})
    score += time_points

    # Confidence appropriateness (5 points possible)
    confidence_points = 0
    if data.is_phishing_identified and data.confidence_level > 70:
        confidence_points = 5
        breakdown.append({"action": "High confidence in correct answer", "points": 5})
    elif not data.is_phishing_identified and data.confidence_level < 50:
        confidence_points = 3
        breakdown.append({"action": "Appropriately uncertain", "points": 3})
    score += confidence_points

    score = max(0, min(100, score))  # Clamp between 0-100

    # Generate RAG-powered feedback
    user_response = {
        "is_phishing_identified": data.is_phishing_identified,
        "identified_indicators": data.identified_indicators,
        "confidence_level": data.confidence_level,
        "time_taken_seconds": data.time_taken_seconds
    }

    feedback = rag.generate_feedback(campaign, user_response, score)

    # Log result to database
    db.log_simulation_result(
        data.user_id,
        data.scenario_id,
        score,
        feedback,
        user_response
    )

    # Update user analytics
    analytics = db.get_user_analytics(data.user_id)
    if analytics:
        # Update existing analytics
        total_sims = (analytics.get('total_campaigns', 0) or 0) + 1
        current_avg = analytics.get('average_score', 0) or 0
        new_avg = ((current_avg * (total_sims - 1)) + score) / total_sims

        db.update_user_analytics(data.user_id, {
            'total_campaigns': total_sims,
            'average_score': round(new_avg, 2),
            'last_trained_at': datetime.now().isoformat()
        })
    else:
        # Create new analytics
        db.update_user_analytics(data.user_id, {
            'total_campaigns': 1,
            'clicks': 0,
            'credential_entries': 0,
            'reports': 0,
            'average_score': score,
            'last_trained_at': datetime.now().isoformat()
        })

    # Add breakdown and grade to response
    grade = get_grade(score)

    return {
        "score": score,
        "grade": grade,
        "breakdown": breakdown,
        "missed_indicators": missed_indicators,
        "feedback": feedback
    }


def get_grade(score: int) -> str:
    """Convert score to letter grade"""
    if score >= 90:
        return "A - Excellent"
    elif score >= 80:
        return "B - Good"
    elif score >= 70:
        return "C - Fair"
    elif score >= 60:
        return "D - Needs Improvement"
    else:
        return "F - High Risk"


# Startup
@app.on_event("startup")
async def startup_event():
    global ai_service
    print("Initializing PhishSim...")
    db.initialize()
    
    # DEBUG: List all campaigns
    try:
        cursor = db.conn.cursor()
        db._execute(cursor, "SELECT * FROM campaigns")
        campaigns = cursor.fetchall()
        print(f"\nDEBUG: Found {len(campaigns)} campaigns in DB:")
        for c in campaigns:
            # Handle both dictionary (RealDictCursor) and tuple (sqlite3) rows
            if isinstance(c, dict):
                print(f" - {c['campaign_id']} ({c['name']})")
            else:
                # Assuming tuple: id is usually first column
                print(f" - {c[0]} ({c[1]})") # Adjust index if needed
        print("DEBUG: End of campaign list\n")
    except Exception as e:
        print(f"DEBUG Error listing campaigns: {e}")

    rag.initialize()
    ai_service = AIService(rag)
    print("PhishSim Ready!")


# Shutdown
@app.on_event("shutdown")
def shutdown():
    db.close()


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)