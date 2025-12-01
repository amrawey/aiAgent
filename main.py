import os
import sys

from dotenv import load_dotenv

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

from google import genai
from google.genai import types
from config import system_prompt, model_name, MAX_ITERS
from generate_content import generate_content


client = genai.Client(api_key=api_key)
messages = [
    types.Content(role="user", parts=[types.Part(text=sys.argv[1])]),
]

def main():
    if len(sys.argv) < 2:
        print("Usage:uv run main.py \"Your inquery here\"")
        sys.exit(1)
    if len(sys.argv) > 2:
        if sys.argv[2] == "--verbose":
            verbose = True
        else:
            verbose = False
    else:
        verbose = False
    iters = 0
    while True:
        iters += 1
        if iters > MAX_ITERS:
            print(f"Maximum iterations ({MAX_ITERS}) reached.")
            sys.exit(1)

        try:
            final_response = generate_content(client, messages, verbose)
            if final_response:
                print("Final response:")
                print(final_response)
                break
        except Exception as e:
            print(f"Error in generate_content: {e}")
            break  # or decide how you want to handle fatal errors
if __name__ == "__main__":
    main()
