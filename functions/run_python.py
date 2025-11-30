import os
import sys
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=[]):
    

    working_dir_abs = os.path.abspath(working_directory)
    target_file_abs = os.path.abspath(os.path.join(working_directory, file_path))

    if not target_file_abs.startswith(working_dir_abs):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    
    if not os.path.isfile(target_file_abs):
        return f'Error: File "{file_path}" not found.'
    
    if not target_file_abs.endswith('.py'):
        return f'Error: "{file_path}" is not a Python file.'

    try:
        result = subprocess.run(
            [sys.executable, target_file_abs] + args,
            capture_output=True,
            text=True,
            cwd=working_dir_abs,
            timeout=30
        )
        output = result.stdout
        error = result.stderr
        if result.returncode != 0:
            return f'Error: Process exited with code {error}'
        if output == "":
            return "No output produced."
    except subprocess.TimeoutExpired:
        return f'Error: Running "{file_path}" timed out'
    except Exception as e:
        return f"Error: executing Python file: {e}"
    
    prefixed_output = f'STDOUT:\n{output}\nSTDERR:\n{error}'
    return prefixed_output

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes the specified Python file with optional arguments, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path to execute, relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="Optional arguments to pass to the Python file.",
                items=types.Schema(type=types.Type.STRING),
            ),
        },
    ),
)