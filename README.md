# AI-Assistant

=======================================

import os
from google import genai
from dotenv import load_dotenv

load_dotenv(override=True)

# 1. Initialize the official Google GenAI client

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# 2. Call the dedicated Gemini TTS model

# You use natural language inside the prompt to dictate voice and style!

response = client.models.generate_audio(
model="gemini-2.5-pro-tts",
prompt="[Voice: Soft, clear, and professional female voice with a British accent] "
"Hello! Welcome back to your engineering dashboard. All API servers are currently operational."
)

# 3. Save the generated audio bytes straight to an MP3 file

with open("dashboard_welcome.mp3", "wb") as f:
f.write(response.audio_bytes)

print("🎉 Success! 'dashboard_welcome.mp3' has been generated.")
