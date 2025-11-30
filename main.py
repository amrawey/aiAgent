import os
import sys

from dotenv import load_dotenv

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

from google import genai

client = genai.Client(api_key=api_key)

from google.genai import types

from functions.get_files_info import get_files_info, schema_get_files_info
from functions.get_files_content import get_file_content, schema_get_file_content
from functions.write_files import schema_write_file, write_file
from functions.run_python import run_python_file, schema_run_python_file

def call_function(function_call_part, verbose=False):
    function_name = function_call_part.name
    function_args = function_call_part.args
    if verbose:
        print(f"Calling function: {function_call_part.name}({function_call_part.args})")
    else:
        print(f" - Calling function: {function_call_part.name}")

    if function_name == "get_files_info":
        return get_files_info(working_directory="./calculator", **function_args)
    elif function_name == "get_file_content":
        return get_file_content(working_directory="./calculator", **function_args)
    elif function_name == "write_file":
        return write_file(working_directory="./calculator", **function_args)
    elif function_name == "run_python_file":
        return run_python_file(working_directory="./calculator", **function_args)
    else:
        return types.Content(
    role="tool",
    parts=[
        types.Part.from_function_response(
            name=function_name,
            response={"error": f"Unknown function: {function_name}"},
        )
    ],
)
    
def main():
    if len(sys.argv) < 2:
        print("Usage:uv run main.py \"Your inquery here\"")
        sys.exit(1)
    
    print("Hello from aiagent!")
    
    print("First Message from the AI")
    system_prompt = """
You are a helpful AI coding agent.

When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

- List files and directories
- Read file contents
- Write or overwrite files
- Execute Python files with optional arguments

All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
"""

    available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_get_file_content,
        schema_write_file,
        schema_run_python_file,
    ]
)
    model_name = "gemini-2.0-flash-001"
    messages = [
    types.Content(role="user", parts=[types.Part(text=sys.argv[1])]),
]
    response = client.models.generate_content(
    model=model_name,
    contents=messages,
    config=types.GenerateContentConfig(
    tools=[available_functions], system_instruction=system_prompt),
)
    if response.function_calls is not None:
        print("The AI made a function call:")
        for function_call in response.function_calls:
            function_response = call_function(function_call, verbose=(len(sys.argv) > 2 and sys.argv[2] == "--verbose"))
            print(f"Function response:\n {function_response}\n")
    else:
        print(f"Printing the AI response:\n {response.text}")

    if len(sys.argv) > 2:
        if sys.argv[2] == "--verbose":
            print(f"User prompt: {sys.argv[1]}\n Prompt tokens: {response.usage_metadata.prompt_token_count}\nResponse tokens: {response.usage_metadata.candidates_token_count}\nTotal tokens: {response.usage_metadata.total_token_count}")


if __name__ == "__main__":
    main()
