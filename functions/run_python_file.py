import os
from pathlib import Path
import subprocess

from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Run the specified python file in python3 interpreter, constrained to the working directory and being a python file also the file will run max 30 seconds. Can also include aditional CLI arguments when running the python file.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The python file we need to run, if not provided or not python file or wiht issues we can not run it.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="An optional array of strings of arguments that can be provided when calling the fucntion",
                items=types.Schema(
                    type=types.Type.STRING,
                )
            ),
        },
    ),
)

def run_python_file(working_directory, file_path, args=[]):
    full_file_path = os.path.join(working_directory, file_path)
    abs_working_directory = Path(working_directory).resolve()
    abs_full_file_path = Path(full_file_path).resolve()

    try:
        abs_full_file_path.relative_to(abs_working_directory)
    except ValueError:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

    if not abs_full_file_path.exists():
        return f'Error: File "{file_path}" not found.'

    if abs_full_file_path.is_file():
        if abs_full_file_path.suffix != ".py":
            return f'Error: "{file_path}" is not a Python file.'

    try:
        final_args =  ["python3", file_path]
        final_args.extend(args)
        output = subprocess.run(
            final_args,
            cwd=abs_working_directory,
            timeout=30,
            capture_output=True
        )
        final_string = f"STDOUT: {output.stdout} STDERR: {output.stderr}"
        if output.returncode != 0:
            final_string += f"Process exited with code {output.returncode}   "
        if output.stdout == "" and output.stderr == "":
            final_string = "No output produced."
        return final_string
    except Exception as e:
        f"Error: executing Python file: {e}"
    