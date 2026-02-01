import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from call_function import available_functions, call_function

def main():
    load_dotenv()
    api_key = os.getenv("GEMINI_API_KEY")

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    config = genai.types.GenerateContentConfig(
        system_instruction=system_prompt,
        tools=[available_functions]
    )

    client = genai.Client(api_key=api_key)

    for _ in range(20):
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            config=config,
            contents=messages
        )

        for candidate in response.candidates:
            messages.append(candidate.content)

        prompt_tokens = response.usage_metadata.prompt_token_count
        response_tokens = response.usage_metadata.candidates_token_count

        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {prompt_tokens}")
            print(f"Response tokens: {response_tokens}")
        
        function_results = []
        if response.function_calls is not None:
            for function_call in response.function_calls:
                function_call_result = call_function(function_call, verbose=args.verbose)
                if not function_call_result.parts:
                    raise ValueError("Function call result has no parts")
                if function_call_result.parts[0].function_response is None:
                    raise ValueError("Function call part has no function response")
                if function_call_result.parts[0].function_response.response is None:
                    raise ValueError("Function call response has no result")
                function_results.append(function_call_result.parts[0])
                if args.verbose:
                    print(f"-> {function_call_result.parts[0].function_response.response}")
                if _ == 20 - 1:
                    print("Maximum function call iterations reached")
                    exit(1)
        else:
            print("Response:")
            print(response.text)
            break
        messages.append(types.Content(role="user", parts=function_results))


if __name__ == "__main__":
    main()
