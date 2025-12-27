# PhishSim

A RAG-powered interactive phishing simulator designed for security awareness training and education.

## Overview

PhishSim is an AI-enhanced platform that helps organizations train their employees to recognize and respond to phishing attacks. The system combines realistic phishing simulations with intelligent, context-aware training powered by Retrieval-Augmented Generation (RAG).

## Features

- **Interactive Phishing Simulations**: Realistic email templates with varying difficulty levels
- **AI-Powered Training**: RAG-based chat assistant that provides personalized guidance and explanations
- **Progress Tracking**: Comprehensive analytics dashboard to monitor user performance and awareness scores
- **Campaign Management**: Create and manage phishing campaigns targeting specific users or groups
- **Real-Time Feedback**: Immediate feedback on user actions to reinforce learning

## Tech Stack

**Backend:**
- FastAPI (Python) - REST API
- ChromaDB - Vector database for RAG
- SQLite - User and campaign data storage
- AI Service - Context-aware training assistance

**Frontend:**
- React - Interactive user interface
- Axios - API communication
- React Router - Navigation

## Getting Started

### Prerequisites

- Docker and Docker Compose
- Node.js 18+ (for local development)
- Python 3.9+ (for local development)

### Quick Start with Docker

1. Copy the environment template and configure your API keys:
```bash
cp .env.example backend/.env
```

2. Edit `backend/.env` and add your OpenAI API key

3. Start the application:
```bash
docker-compose up -d
```

4. Access the application at `http://localhost:3000`

### Local Development

**Backend:**
```bash
cd backend
pip install -r requirements.txt
python main.py
```

**Frontend:**
```bash
cd frontend
npm install
npm start
```

## How It Works

1. **Admin Setup**: Administrators create phishing campaigns using pre-built templates
2. **User Engagement**: Users receive simulated phishing emails and interact with fake login pages
3. **Behavior Tracking**: The system tracks user actions (clicks, credential submissions, reports)
4. **AI Training**: Users can chat with an AI assistant to learn about phishing indicators and best practices
5. **Analytics**: Administrators view detailed reports on user awareness levels and campaign effectiveness

## Use Case

This tool is intended for **authorized security awareness training** in educational and corporate environments. It helps security teams assess and improve their organization's resilience against phishing attacks.

## License

This project is for educational and authorized training purposes only.
