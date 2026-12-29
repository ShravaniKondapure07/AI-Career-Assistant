
from dotenv import load_dotenv
from google import genai
import os

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("API key not found. Check your .env file.")

else:
    try:
        client = genai.Client(api_key=api_key)

        response = client.models.generate_content(
         model="gemini-3.5-flash-lite",
            contents="Explain what a Primary Key is in simple words."
        )

        print("Gemini connection successful!")
        print(response.text)

    except Exception as e:
        print("Gemini connection failed:")
        print(e)
