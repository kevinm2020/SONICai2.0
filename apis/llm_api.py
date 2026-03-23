import os
import openai
from utils.helpers import debug_log

# Load OpenAI key from environment variable
openai.api_key = os.getenv("OPENAI_API_KEY")

def analyze_with_llm(formatted_data):
    """
    Send the combined song data to OpenAI GPT for analysis.
    Returns the text output.
    """
    if not openai.api_key:
        debug_log("LLM", "API key not set. Running in mock mode.")
        return "--- Sonic AI Analysis (Mock Mode) ---\nSonic Profile: Mock output"

    try:
        response = openai.ChatCompletion.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a music analyst."},
                {"role": "user", "content": formatted_data}
            ],
            temperature=0.7,
            max_tokens=500
        )
        result = response['choices'][0]['message']['content']
        return result
    except Exception as e:
        debug_log("LLM", f"OpenAI request failed: {e}")
        return "--- Sonic AI Analysis (Mock Mode) ---\nSonic Profile: Mock output"