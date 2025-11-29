import os
import sys

from dotenv import load_dotenv

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

from google import genai

client = genai.Client(api_key=api_key)

from google.genai import types

def main():
    if len(sys.argv) < 2:
        print("Usage:uv run main.py \"Your inquery here\"")
        sys.exit(1)
    
    print("Hello from aiagent!")
    
    print("First Message from the AI")

    messages = [
    types.Content(role="user", parts=[types.Part(text=sys.argv[1])]),
]
    response = client.models.generate_content(
    model="gemini-2.0-flash-001",
    contents=messages,
)
    if len(sys.argv) > 2:
        if sys.argv[2] == "--verbose":
            print(f"Printing the AI response:\n {response.text}\nUser prompt: {sys.argv[1]}\n Prompt tokens: {response.usage_metadata.prompt_token_count}\nResponse tokens: {response.usage_metadata.candidates_token_count}\nTotal tokens: {response.usage_metadata.total_token_count}")


if __name__ == "__main__":
    main()
