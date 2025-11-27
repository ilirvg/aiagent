import os
from pathlib import Path

from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Overwrites or writes to a new file the content requested on the file specified by the file path, constrained to the working directory. If the file does not exist we will create a new file in the specified location and add the content requested",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path we need to read the content relative to the working directory",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content we need to write on the file",
            ),
        },
    ),
)

def write_file(working_directory, file_path, content):
    full_file_path = os.path.join(working_directory, file_path)
    abs_working_directory = Path(working_directory).resolve()
    abs_full_file_path = Path(full_file_path).resolve()

    try:
        abs_full_file_path.relative_to(abs_working_directory)
    except ValueError:
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    
    if not abs_full_file_path.parent.is_dir():
        try:
            abs_full_file_path.parent.mkdir(parents=True, exist_ok=True)
        except Exception as e:
            return f'Error: Cannot create direcotry for the path {file_path} with exception {e}'

    # Check if the target path exists and is a directory
    if abs_full_file_path.exists() and abs_full_file_path.is_dir():
        return f'Error: Cannot write to "{file_path}" as it already exists as a directory'

    try:
        abs_full_file_path.write_text(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        return f'Error: Cannot write on the file {file_path} with exception {e}'

