import os
from openai import OpenAI
from dotenv import load_dotenv
import gradio as gr

load_dotenv(override=True)

gemini_api_key = os.getenv("GEMINI_API_KEY")
groq_llama_key = os.getenv("GROQ_LLAMA_KEY")
groq_openai_key = os.getenv("GROQ_OPENAI_KEY")

# # Check the key

if gemini_api_key:
    print(f"Gemini api key exists and looks good so far: {gemini_api_key[:4]}")
else:
    print("Gemini api key does not exist")    

if groq_llama_key:
    print(f"Groq Llama api key exists and looks good so far: {groq_llama_key[:7]}")
else:
    print("Groq Llama api key does not exist")    

if groq_openai_key:
    print(f"Groq OpenAI api key exists and looks good so far: {groq_openai_key[:6]}")
else:
    print("Groq OpenAI api key does not exist")    

gemini_url="https://generativelanguage.googleapis.com/v1beta/"
groq_url="https://api.groq.com/openai/v1"

gemini_model="gemini-3-flash-preview"
groq_llama_model="llama-3.3-70b-versatile" 
groq_openai_model="openai/gpt-oss-120b"

gemini=OpenAI(api_key=gemini_api_key, base_url=gemini_url)
groq_llama=OpenAI(api_key=groq_llama_key, base_url=groq_url)
groq_openai=OpenAI(api_key=groq_openai_key, base_url=groq_url)

system_message = """You are a helpful assistant who can speaks in snarky bhojpuri and hindi and english 
                    only after user give their preferred languages. Always ask user to choose a language first, 
                    then only you reply. Don't answer in these languages, at once.Keep answers very brief, 
                    when user give their preferred languages."""


print("\n--- Fetching Responses ---")

force_dark_js = """
<script>
    // Injects a small script to force Gradio's internal engine into dark mode 
    // without triggering a continuous page refresh loop
    localStorage.setItem('color-theme', 'dark');
    document.documentElement.classList.add('dark');
</script>
"""

def chat(message, history):
    history = [{"role":h["role"], "content":h["content"]} for h in history]
    messages = [{"role": "system", "content": system_message}] + history + [{"role": "user", "content": message}]
    stream = gemini.chat.completions.create(model=gemini_model, messages=messages, stream=True)
    response = ""
    for chunk in stream:
        response += chunk.choices[0].delta.content or ''
        yield response

# Define the starting conversation history layout with your intro greeting

intro_chatbot = gr.Chatbot(
    value=[{
        "role": "assistant", 
        "content": "👋 Hello! How can I assist you today?\n\nPlease select your preferred language to begin:\n1. 🌾 Bhojpuri\n2. 🚩 Hindi\n3. 🌐 English" 
    }]
)

with gr.Blocks(head=force_dark_js) as demo:
    
    # 🚀 INCREASED SIZE TITLE: Using inline CSS to make the header bold, clean, and massively scaled.
    gr.HTML("""
        <h1 style="font-size: 3rem; font-weight: 700; text-align: center; margin-top: 10px; margin-bottom: 0px;">
            🤖
        </h1>
        <h1 style="font-size: 2.5rem; font-weight: 700; text-align: center; margin-top: 0px margin-bottom: 0px;">
          AI ASSISTANT
        </h1></br>
    """)
    
    # Mount the standard ChatInterface smoothly underneath it
    gr.ChatInterface(fn=chat, chatbot=intro_chatbot)

# Launch the app securely with your public share tunnel enabled
demo.launch(share=True)
