import google.generativeai as genai
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Get API key
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Configure Gemini
genai.configure(api_key=GEMINI_API_KEY)

# Load model
model = genai.GenerativeModel("gemini-2.5-flash-lite")


def get_gemini_response(user_message, chat_history):

    # Convert previous chats into context
    history_text = ""

    for user, ai in chat_history[-5:]:
        history_text += f"""
        User: {user}
        AI: {ai}
        """

    prompt = f"""
    You are a professional AI Gym Coach.

    Your responsibilities:
    - Help with workouts
    - Suggest diet improvements
    - Motivate the user
    - Track fitness progress
    - Give beginner-friendly advice

    Previous Conversation:
    {history_text}

    Current User Message:
    {user_message}
    """

    response = model.generate_content(prompt)

    return response.text