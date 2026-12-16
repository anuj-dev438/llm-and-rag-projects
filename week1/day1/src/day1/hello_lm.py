
import os

from dotenv import load_dotenv
from groq import Groq

# Load environment variables
load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("API key kaha hai bhai!")

# Initialize Groq client
client = Groq(api_key=my_api_key)

# Model name
model = "openai/gpt-oss-120b"

# User prompt
prompt = "Do you know Padho with Pratyush?"

# Messages
messages = [
    {
        "role": "user",
        "content": prompt
    }
]

# Generate response
response = client.chat.completions.create(
    model=model,
    messages=messages
)

print(response.choices[0].message.content)
