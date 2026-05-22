import os
import google.generativeai as genai
from dotenv import load_dotenv

# Load .env file
load_dotenv()

# Get API key
API_KEY = os.getenv("GOOGLE_API_KEY")

# Configure Gemini
genai.configure(api_key=API_KEY)


# =====================================================
# GET WORKING MODEL
# =====================================================

def get_model():

    try:

        # List available models

        models = genai.list_models()

        available_models = []

        for model in models:

            if "generateContent" in model.supported_generation_methods:

                available_models.append(model.name)

        print("\nAvailable Models:")

        for m in available_models:
            print(m)

        # Preferred working models

        preferred = [
            "models/gemini-2.0-flash",
            "models/gemini-1.5-flash",
            "models/gemini-1.5-pro"
        ]

        for model_name in preferred:

            if model_name in available_models:

                print(f"\nUsing Model: {model_name}")

                return genai.GenerativeModel(model_name)

        # Fallback

        if available_models:

            print(f"\nFallback Model: {available_models[0]}")

            return genai.GenerativeModel(
                available_models[0]
            )

        return None

    except Exception as e:

        print("Model loading error:", e)

        return None


# Load model
model = get_model()


# =====================================================
# CHAT FUNCTION
# =====================================================

def ask_bot(message):

    if not model:

        return (
            "AI model could not load properly."
        )

    try:

        prompt = f"""
You are a supportive AI mental health chatbot.

Keep responses:
- short
- caring
- supportive

User:
{message}

Assistant:
"""

        response = model.generate_content(prompt)

        return response.text.strip()

    except Exception as e:

        print("Gemini Error:", e)

        return (
            "Server Error. Please try again."
        )