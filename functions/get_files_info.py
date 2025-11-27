import os
from pathlib import Path
from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)

def get_files_info(working_directory, directory = "."):
    contents  = ""
    full_path = os.path.join(working_directory, directory)
    abs_working_directory = Path(working_directory).resolve()
    abs_full_path = Path(full_path).resolve()

    try:
        abs_full_path.relative_to(abs_working_directory)
    except ValueError:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

    if not abs_full_path.is_dir():
        return f'Error: "{directory}" is not a directory'

    try:
        for item in abs_full_path.iterdir():
            if item.name.startswith("__"):
                continue
            file_size = item.stat().st_size
            contents += f"- {item.name}: file_size={file_size}, is_dir={item.is_dir()}\n"
    except (PermissionError, OSError) as e:
        return f'Error: Can not get the content on directory with error: {e}'

    return contents    