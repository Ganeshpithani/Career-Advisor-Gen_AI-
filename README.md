# Career Advisor Gen AI Chatbot

## Project Overview

This project implements a production-ready AI chatbot powered by the **Google Gemini Generative AI API**.

The chatbot is designed for the **Career Advisor domain** and provides structured career guidance to users. It follows real-world AI engineering practices such as:

- Modular architecture
- Prompt engineering
- Conversation memory
- Logging
- Secure API handling

The application supports **multi-turn conversations**, meaning the chatbot remembers previous messages and maintains context while interacting with the user.

The user interface is built using **Streamlit**, and the application can be deployed on **AWS EC2** for public access.

---

## Features

- Domain-specific Career Advisor chatbot
- Powered by Google Gemini GenAI API
- Multi-turn conversation memory
- Structured AI responses
- Advanced prompt engineering
- Logging and error handling
- Secure API key management using environment variables
- Interactive chat UI using Streamlit
- Cloud deployment using AWS EC2
- Modular and clean architecture

---

## System Architecture

```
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
```

---

## Project Structure

```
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
```

### File Description

**app.py**  
Main application file that runs the Streamlit interface and manages user interaction.

**gemini_service.py**  
Handles communication with the Google Gemini API.

**prompt_manager.py**  
Responsible for prompt engineering and structuring prompts sent to the LLM.

**memory_manager.py**  
Stores and retrieves conversation history for multi-turn chat.

**logger_config.py**  
Configures application logging for debugging and monitoring.

**requirements.txt**  
Contains all required Python dependencies.

**.env**  
Stores secure environment variables such as API keys.

---

## Technologies Used

- Python
- Google Gemini Generative AI API
- Streamlit
- Python Dotenv
- Python Logging Module
- AWS EC2 (Deployment)

---

## Installation and Setup

### 1. Clone the Repository

```
git clone https://github.com/yourusername/gemini-career-chatbot.git
cd gemini-career-chatbot
```

### 2. Install Required Packages

```
pip install -r requirements.txt
```

---

## Configure Environment Variables

Create a `.env` file in the root folder.

Example:

```
GEMINI_API_KEY=your_api_key_here
```

You can obtain the API key from **Google AI Studio**.

---

## Run the Application

Start the Streamlit server.

```
streamlit run app.py
```

Open your browser and go to:

```
http://localhost:8501
```

---

## Example Interaction

### User Question

```
How can I become a data analyst?
```

### Chatbot Response

```
Career Overview:
A Data Analyst collects and analyzes data to help organizations make decisions.

Required Skills:
Python
SQL
Data Visualization

Next Steps:
1. Learn Python
2. Practice SQL queries
3. Work on real data projects
```

---

## Logging

The system logs important events including:

- User queries
- Gemini API calls
- System errors

Logs are stored in:

```
chatbot.log
```

Example log entry:

```
INFO - Gemini API response received
```

---

## Deployment on AWS EC2

Steps to deploy:

1. Launch an AWS EC2 instance
2. Install Python and dependencies
3. Upload the project code
4. Configure environment variables
5. Run the Streamlit application

Example public access URL:

```
http://EC2_PUBLIC_IP:8501
```

---

## Future Improvements

Possible enhancements include:

- Implement RAG (Retrieval-Augmented Generation)
- Add vector database integration
- Implement user authentication
- Containerize the application using Docker
- Improve UI design

---

## Author

**Ganesh**

Student | Learning AI, Python, and Data Science
