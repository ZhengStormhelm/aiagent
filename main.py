import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types

from prompts import system_prompt
from call_function import call_function, available_functions

def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)
    verbose = "--verbose" in sys.argv
    args = []

    for arg in sys.argv[1:]:
        if not arg.startswith("--"):
            args.append(arg)

    if not args:
        print("AI Code Assistant")
        print('\nUsage: python main.py "your prompt here" [--verbose]')
        print('Example: python main.py "How do I build a calculator app?"')
        sys.exit(1)

    user_prompt = " ".join(args)

    if verbose:
        print(f"User prompt: {user_prompt}")

    messages = [
        types.Content(role="user", 
        parts=[types.Part(text=user_prompt)]),
    ]
    response = generate_content(client, messages, verbose)

    messages.append(
        types.Content(role="user", 
        parts=[types.Part(response)]),
    )

    i = 0

    while i <= 20:
        try:
            response = generate_content(clientm, messages, verbose)

            if isinstance(response, string):
                break
            i += 1
        except Exception as e:
            raise f"Error: {e}"
            
def generate_content(client, messages, verbose):
    response = client.models.generate_content(
        model='gemini-2.0-flash-001', 
        contents=messages,
        config=types.GenerateContentConfig(
           tools=[available_functions], system_instruction=system_prompt
        ),
    )

    if verbose:
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

    if not response.function_calls:
        return response.text
    
    function_responses = []
        
    for candidate in response.candidates:
        function_responses.append(candidate.content)

    for function_call_part in response.function_calls:     
        function_call_result = call_function(function_call_part)

        if (
            not function_call_result.parts
            or not function_call_result.parts[0].function_response
        ):
            raise Exception("Empty function call result")

        if verbose:
            print(f"-> {function_call_result.parts[0].function_response.response}")
            
        function_responses.append(function_call_result.parts[0])

    if not function_responses:
        raise Exception("no function responses generated, exiting.")
    
    return function_responses

if __name__ == "__main__":
    main()