import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types

from functions.get_files_info import schema_get_files_info
from functions.get_file_content import schema_get_file_content
from functions.run_python_file import schema_run_python_file
from functions.write_file import schema_write_file
from functions.call_function import call_function

system_prompt = """
You are a helpful AI coding agent.

When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

- List files and directories
- Read file contents
- Execute Python files with optional arguments
- Write or overwrite files

All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
"""

def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    verbose = "--verbose" in sys.argv
    args = []
    for arg in sys.argv[1:]:
        if not arg.startswith("--"):
            args.append(arg)

    if not args:
        print("Argumment not priveded. Exiting")
        sys.exit(1)

    user_prompt = " ".join(args)
    
    messages = [
        types.Content(
            parts=[types.Part(text=user_prompt)],
            role="user"
        )
    ]

    available_functions = types.Tool(
        function_declarations=[
            schema_get_files_info,
            schema_get_file_content,
            schema_run_python_file,
            schema_write_file
        ]
    )

    config=types.GenerateContentConfig(
        tools=[available_functions],
        system_instruction=system_prompt
    )

    client = genai.Client(api_key=api_key)
    generate_content(client, messages, verbose, user_prompt, config)
    
def generate_content(client: genai.Client, messages: list[types.Content], verbose: bool, user_prompt: str, config: types.GenerateContentConfig) -> None:
    max_iters = 20
    
    for i in range(0, max_iters):
        response: types.GenerateContentResponse = client.models.generate_content(
            model='gemini-2.0-flash-001',
            contents=messages,
            config=config
        )
            
        if(verbose):
            print("User prompt: ", user_prompt)
            print("Prompt tokens:", response.usage_metadata. prompt_token_count)
            print("Response tokens:", response.usage_metadata.candidates_token_count)

        if response.candidates:
            for candidate in response.candidates:
                if candidate is None or candidate.content is None:
                    continue
                messages.append(candidate.content)

        if response.function_calls:
            for function_call_part in response.function_calls:
                    result = call_function(function_call_part, verbose)
                    messages.append(result)
        else:
            print(response.text)
            return

main()