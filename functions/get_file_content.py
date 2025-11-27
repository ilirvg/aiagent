from pathlib import Path
import os
from config import MAX_CHAR
from google.genai import types

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Read the content of the file specified, constrained to the working directory, and max characters of 10000.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path we need to read the content relative to the working directory",
            ),
        },
    ),
)

def get_file_content(working_directory, file_path):
    full_file_path = os.path.join(working_directory, file_path)
    abs_working_directory = Path(working_directory).resolve()
    abs_full_file_path = Path(full_file_path).resolve()

    try:
        abs_full_file_path.relative_to(abs_working_directory)
    except ValueError:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

    if not abs_full_file_path.is_file():
        return f'Error: File not found or is not a regular file: "{file_path}"'

    try:
        with open(abs_full_file_path, "r") as file:
            file_content_string = file.read(MAX_CHAR)
            if len(file_content_string) >= MAX_CHAR:
                file_content_string += '[...File "{file_path}" truncated at 10000 characters]'
        return file_content_string
    except (FileNotFoundError, PermissionError, OSError) as e:
        return f'Error: Unable to read the content of the file with error: {e}'