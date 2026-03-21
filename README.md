# Career-Advisor-Gen_AI-
Building a Production-Ready Domain-Specific Chatbot using Gemini GenAI API
Project Overview

This project implements a production-ready AI chatbot powered by the Google Gemini Generative AI API.
The chatbot is designed for a specific domain (Career Advisor) and follows real-world AI engineering practices such as modular architecture, prompt engineering, conversation memory, logging, and secure API handling.

The application provides structured career guidance to users and supports multi-turn conversations while maintaining context.

The system is deployed using Streamlit for the UI and can be deployed on AWS EC2 for public access.

Features
Domain-specific Career Advisor chatbot
Powered by Google Gemini GenAI API
Multi-turn conversation memory
Structured AI responses
Advanced prompt engineering
Logging and error handling
Secure API key management using environment variables
Interactive chat UI using Streamlit
Cloud deployment using AWS EC2
Modular and clean architecture
Project Architecture
User
  ↓
Streamlit UI
  ↓
Backend Layer
  ↓
Prompt Engineering Module
  ↓
Gemini API
  ↓
Response Processing
  ↓
UI Rendering
Project Structure
Gen_AI_Bot
│
├── app.py                 # Streamlit UI
├── gemini_service.py      # Gemini API integration
├── prompt_manager.py      # Prompt engineering module
├── memory_manager.py      # Conversation memory management
├── logger_config.py       # Logging configuration
├── requirements.txt       # Project dependencies
├── .env                   # Environment variables (API key)
└── README.md              # Project documentation
Technologies Used
Python
Google Gemini GenAI API
Streamlit
dotenv
Logging module
AWS EC2 (Deployment)
Installation and Setup
Step 1: Clone the Repository
git clone https://github.com/yourusername/gemini-career-chatbot.git
cd gemini-career-chatbot
Step 2: Install Dependencies
pip install -r requirements.txt
Step 3: Add Gemini API Key

Create a .env file in the project root.

Example:

GEMINI_API_KEY=your_api_key_here

You can generate an API key from Google AI Studio.

Step 4: Run the Application

Start the Streamlit server:

streamlit run app.py

The chatbot will open in your browser:

http://localhost:8501
Example Interaction

User:

How can I become a data scientist?

Chatbot Response:

Career Overview:
A Data Scientist analyzes large datasets to extract insights and build predictive models.

Required Skills:
• Python
• Statistics
• Machine Learning

Next Steps:
1. Learn Python programming
2. Study statistics and probability
3. Practice machine learning projects
Deployment on AWS EC2

Steps:

Launch an EC2 instance
Install Python and dependencies
Upload the project code
Configure environment variables
Run the Streamlit server

Example public access:

http://<EC2_PUBLIC_IP>:8501
Logging

The application logs important events such as:

User queries
API calls
Errors

Logs are stored in:

chatbot.log

Example log entry:

2026-03-08 19:10:02 - INFO - Gemini API response received
Prompt Engineering Strategy

The chatbot uses structured prompts to ensure consistent responses.

Prompt includes:

Role definition
Domain restriction
Conversation history
Structured response format

This improves response quality and reliability.

Future Improvements

Possible enhancements:

Add vector database for knowledge retrieval
Implement RAG (Retrieval-Augmented Generation)
Add authentication system
Deploy using Docker
Add chat export feature
Author

Ganesh

Student | AI & Data Science Enthusiast
