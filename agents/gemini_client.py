import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Fast and inexpensive model
flash_model = genai.GenerativeModel("gemini-2.5-flash")

# Higher-quality model
pro_model = genai.GenerativeModel("gemini-2.5-flash")