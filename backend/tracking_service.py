"""
Tracking Service for Phishing Link Tracking and Event Logging
"""

import base64
import json
import secrets
from typing import Dict, Optional
from datetime import datetime


class TrackingService:
    """Service for generating and managing tracking tokens"""
    
    def __init__(self):
        self.secret_key = secrets.token_hex(32)
    
    def generate_token(self, user_id: str, campaign_id: str) -> str:
        """
        Generate a tracking token that encodes user_id and campaign_id
        
        Args:
            user_id: User identifier
            campaign_id: Campaign identifier
            
        Returns:
            Base64-encoded tracking token
        """
        payload = {
            "user_id": user_id,
            "campaign_id": campaign_id,
            "timestamp": datetime.now().isoformat()
        }
        
        # Convert to JSON and encode
        json_payload = json.dumps(payload)
        token = base64.urlsafe_b64encode(json_payload.encode()).decode()
        
        return token
    
    def decode_token(self, token: str) -> Optional[Dict]:
        """
        Decode a tracking token to extract user_id and campaign_id
        
        Args:
            token: Base64-encoded tracking token
            
        Returns:
            Dictionary with user_id, campaign_id, and timestamp
        """
        try:
            # Decode from base64
            decoded = base64.urlsafe_b64decode(token.encode()).decode()
            payload = json.loads(decoded)
            
            return {
                "user_id": payload["user_id"],
                "campaign_id": payload["campaign_id"],
                "timestamp": payload["timestamp"]
            }
        except Exception as e:
            print(f"Error decoding token: {e}")
            return None
    
    def create_session_id(self) -> str:
        """Generate a unique session ID for training"""
        return f"session_{secrets.token_hex(16)}"
    
    def log_event(
        self,
        db,
        user_id: str,
        campaign_id: str,
        event_type: str,
        session_id: Optional[str] = None,
        ip_address: str = "",
        user_agent: str = ""
    ) -> Dict:
        """
        Log a phishing event to the database
        
        Args:
            db: Database instance
            user_id: User identifier
            campaign_id: Campaign identifier
            event_type: Type of event (email_sent, link_clicked, credentials_entered, reported)
            session_id: Optional session identifier
            ip_address: User's IP address
            user_agent: User's browser user agent
            
        Returns:
            Event record
        """
        event = {
            "user_id": user_id,
            "campaign_id": campaign_id,
            "event_type": event_type,
            "session_id": session_id,
            "ip_address": ip_address,
            "user_agent": user_agent,
            "timestamp": datetime.now().isoformat()
        }
        
        # Log to database
        db.log_phishing_event(event)
        
        return event


def calculate_awareness_score(events: Dict, training_data: Dict) -> Dict:
    """
    Calculate user awareness score based on actions and training completion
    
    Args:
        events: Dictionary of event types and their occurrence
        training_data: Training session data
        
    Returns:
        Dictionary with score and breakdown
    """
    base_score = 100
    breakdown = []
    
    # Penalties
    if events.get('link_clicked'):
        base_score -= 20
        breakdown.append({"action": "Clicked phishing link", "points": -20})
    
    if events.get('credentials_entered'):
        base_score -= 30
        breakdown.append({"action": "Entered credentials", "points": -30})
    
    if events.get('opened_attachment'):
        base_score -= 25
        breakdown.append({"action": "Opened malicious attachment", "points": -25})
    
    # Bonuses
    if events.get('reported_immediately'):
        base_score += 30
        breakdown.append({"action": "Reported phishing immediately", "points": +30})
    
    if training_data.get('completed'):
        base_score += 12
        breakdown.append({"action": "Completed training session", "points": +12})
    
    questions_asked = training_data.get('questions_asked', 0)
    if questions_asked >= 3:
        base_score += 8
        breakdown.append({"action": f"Asked {questions_asked} questions", "points": +8})
    
    time_spent = training_data.get('time_spent_seconds', 0)
    if time_spent > 120:  # 2 minutes
        base_score += 5
        breakdown.append({"action": "Engaged with training (2+ min)", "points": +5})
    
    # Ensure score is between 0 and 100
    final_score = max(0, min(100, base_score))
    
    return {
        "score": final_score,
        "breakdown": breakdown,
        "grade": get_grade(final_score)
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
