# Career-Advisor-Gen_AI-
Project Overview

This project implements a production-ready AI chatbot powered by the Google Gemini Generative AI API.
The chatbot is designed for a specific domain (Career Advisor) and follows real-world AI engineering practices such as modular architecture, prompt engineering, conversation memory, logging, and secure API handling.

The application provides structured career guidance to users and supports multi-turn conversations while maintaining context.

The system is deployed using Streamlit for the UI and can be deployed on AWS EC2 for public access.

##Features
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

##System Architecture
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


##Project Structure
Gen_AI_Bot
│
├── app.py
├── gemini_service.py
├── prompt_manager.py
├── memory_manager.py
├── logger_config.py
├── requirements.txt
├── .env
└── README.md

##Technologies Used
Python
Google Gemini Generative AI API
Streamlit
Python Dotenv
Logging module
AWS EC2 (for deployment)

##Installation and Setup
###Clone the Repository
git clone https://github.com/yourusername/gemini-career-chatbot.git
cd gemini-career-chatbot

#Install Required Packages
pip install -r requirements.txt

##Configure Environment Variables
Create a .env file in the root folder.

Example:

GEMINI_API_KEY=your_api_key_here

You can obtain the API key from Google AI Studio.

##Run the Application

Start the Streamlit server.
streamlit run app.py

Open your browser and go to:

http://localhost:8501

##Example Interaction

User Question:

How can I become a data analyst?

Chatbot Response:

Career Overview:
A Data Analyst collects and analyzes data to help organizations make decisions.

Required Skills:
Python
SQL
Data Visualization

Next Steps:
1 Learn Python
2 Practice SQL queries
3 Work on real data projects

##Logging

The system logs important events including:

User queries
Gemini API calls
System errors

Logs are stored in:

chatbot.log

Example log entry:

INFO - Gemini API response received


##Deployment on AWS EC2

Steps to deploy:

Launch an EC2 instance
Install Python and dependencies
Upload the project code
Configure environment variables
Run the Streamlit application

Public access example:

http://EC2_PUBLIC_IP:8501

##Future Improvements

Possible enhancements include:

Implement RAG (Retrieval-Augmented Generation)
Add vector database integration
Implement user authentication
Containerize the application using Docker
Improve UI design

##Author

Ganesh
Student | Learning AI, Python, and Data Science
