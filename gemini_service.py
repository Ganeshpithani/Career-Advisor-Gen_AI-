# gemini_service.py

import os
import google.generativeai as genai
from dotenv import load_dotenv
from logger_config import logger

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

genai.configure(api_key=API_KEY)

model = genai.GenerativeModel("gemini-2.5-flash")


def generate_response(prompt):

    try:

        logger.info("Sending request to Gemini API")

        response = model.generate_content(prompt)

        logger.info("Gemini API response received")

        return response.text

    except Exception as e:

        logger.error(f"Gemini API error: {e}")

        return "Sorry, the AI service is temporarily unavailable."