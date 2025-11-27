from google.genai import types
from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.run_python_file import run_python_file
from functions.write_file import write_file

working_direcotry = "calculator"

def call_function(function_call_part:types.FunctionCall, verbose=False):
    if verbose:
        print(f"Calling function: {function_call_part.name}({function_call_part.args})")
    else:
        print(f" - Calling function: {function_call_part.name}")
    
    result = ""
    match function_call_part.name:
        case "get_files_info":
            result = get_files_info(working_direcotry, **function_call_part.args)
        case "get_file_content":
            result = get_file_content(working_direcotry, **function_call_part.args)
        case "run_python_file":
            result = run_python_file(working_direcotry, **function_call_part.args)
        case "write_file":
            result = write_file(working_direcotry, **function_call_part.args)

    if result == "":
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_call_part.name,
                    response={"error": f"Unknown function: {function_call_part.name}"},
                )
            ],
        )
    else:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_call_part.name,
                    response={"result": result},
                )
            ],
        )