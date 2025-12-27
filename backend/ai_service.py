"""
AI Service for RAG-Powered Feedback Generation
"""

import os
from typing import Dict, List
from openai import OpenAI


class AIService:
    """Service for generating AI-powered feedback using RAG"""
    
    def __init__(self, rag_engine):
        """
        Initialize AI service
        
        Args:
            rag_engine: RAGEngine instance for context retrieval
        """
        self.rag_engine = rag_engine
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        self.model = "gpt-3.5-turbo"
    
    def generate_initial_feedback(
        self,
        scenario: Dict,
        user_action: str,
        user_role: str = "general"
    ) -> Dict:
        """
        Generate initial AI feedback when training starts
        
        Args:
            scenario: Campaign/scenario details
            user_action: What the user did (clicked_link, entered_credentials)
            user_role: User's role (finance, hr, it, executive, general)
            
        Returns:
            Dictionary with feedback text and RAG sources
        """
        # Build query for RAG retrieval
        query = f"{scenario['email_subject']} {scenario['email_body'][:300]} {user_role} {user_action}"
        
        # Retrieve context from knowledge base
        context_data = self.rag_engine.retrieve_context(query, n_results=4)
        
        # Build prompt
        prompt = self._build_initial_feedback_prompt(
            scenario, user_action, user_role, context_data['documents']
        )
        
        # Generate response
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": "You are a cybersecurity trainer providing educational feedback. Be encouraging but clear about risks. Keep responses under 200 words."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0.7,
                max_tokens=300
            )
            
            feedback_text = response.choices[0].message.content
            
            return {
                "feedback_text": feedback_text,
                "rag_sources": context_data['sources'],
                "context_preview": context_data['documents'][:200] if context_data['documents'] else ""
            }
        except Exception as e:
            print(f"Error generating feedback: {e}")
            return {
                "feedback_text": "Unable to generate AI feedback at this time. Please contact support.",
                "rag_sources": [],
                "context_preview": ""
            }
    
    def generate_chat_response(
        self,
        training_session_id: str,
        user_message: str,
        scenario: Dict,
        chat_history: List[Dict],
        user_role: str = "general"
    ) -> Dict:
        """
        Generate AI response to user question during training
        
        Args:
            training_session_id: Training session identifier
            user_message: User's question
            scenario: Campaign/scenario details
            chat_history: Previous chat messages
            user_role: User's role
            
        Returns:
            Dictionary with AI response and RAG sources
        """
        # Build query combining user message and scenario context
        query = f"{user_message} {scenario['email_subject']} {user_role}"
        
        # Retrieve relevant context
        context_data = self.rag_engine.retrieve_context(query, n_results=3)
        
        # Build prompt with chat history
        prompt = self._build_chat_prompt(
            user_message, scenario, context_data['documents'], chat_history, user_role
        )
        
        # Generate response
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": "You are a helpful cybersecurity trainer. Answer questions clearly and educationally. Reference the provided context. Keep responses concise (under 150 words)."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0.7,
                max_tokens=250
            )
            
            ai_response = response.choices[0].message.content
            
            return {
                "response": ai_response,
                "rag_sources": context_data['sources'],
                "timestamp": None  # Will be set by caller
            }
        except Exception as e:
            print(f"Error generating chat response: {e}")
            return {
                "response": "I'm having trouble generating a response. Please try rephrasing your question.",
                "rag_sources": [],
                "timestamp": None
            }
    
    def _build_initial_feedback_prompt(
        self,
        scenario: Dict,
        user_action: str,
        user_role: str,
        context: str
    ) -> str:
        """Build prompt for initial feedback"""
        
        action_descriptions = {
            "clicked_link": "clicked the phishing link",
            "entered_credentials": "clicked the link AND entered credentials",
            "reported": "reported the email as suspicious"
        }
        
        action_desc = action_descriptions.get(user_action, "interacted with the email")
        
        prompt = f"""You are a cybersecurity trainer. A user just {action_desc} in a phishing simulation.

SCENARIO:
Subject: {scenario['email_subject']}
Body: {scenario['email_body'][:400]}
Sender: {scenario.get('sender_email', 'unknown')}

USER DETAILS:
- Role: {user_role}
- Action: {action_desc}

SECURITY KNOWLEDGE CONTEXT:
{context}

Provide educational feedback that:
1. Explains what just happened (what attack technique was used)
2. Why they were targeted (role-specific if applicable)
3. What they should do differently next time (actionable steps)
4. Reference relevant MITRE technique if applicable

Be encouraging and educational, not punishing. Keep it conversational and under 200 words.
"""
        return prompt
    
    def _build_chat_prompt(
        self,
        user_message: str,
        scenario: Dict,
        context: str,
        chat_history: List[Dict],
        user_role: str
    ) -> str:
        """Build prompt for chat response"""
        
        # Format chat history
        history_text = ""
        if chat_history:
            for msg in chat_history[-3:]:  # Last 3 messages for context
                role = "User" if msg.get("role") == "user" else "AI"
                history_text += f"{role}: {msg.get('content', '')}\n"
        
        prompt = f"""You are answering a user's question during phishing awareness training.

SCENARIO CONTEXT:
Subject: {scenario['email_subject']}
Phishing Type: {scenario.get('phishing_type', 'unknown')}
User Role: {user_role}

RELEVANT SECURITY KNOWLEDGE:
{context}

RECENT CONVERSATION:
{history_text}

USER'S QUESTION:
{user_message}

Provide a clear, educational answer using the security knowledge provided. Reference specific sources when relevant (e.g., "According to MITRE ATT&CK..."). Keep response under 150 words.
"""
        return prompt
