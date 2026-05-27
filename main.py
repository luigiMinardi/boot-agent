import os
import argparse

from dotenv import load_dotenv
from google import genai
from typing import Protocol
from google.genai import types
from prompts import system_prompt

from functions.call_function import available_functions, call_function

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

if api_key is None:
    raise RuntimeError("GEMINI_API_KEY must be set in the '.env' file")

client = genai.Client(api_key=api_key)


class Args(Protocol):
    """Type hints for CLI arguments"""
    user_prompt: str
    verbose: bool


parser = argparse.ArgumentParser(description="gemini CLI query interface")
parser.add_argument("user_prompt", type=str,
                    help="The prompt to send to gemini")
parser.add_argument("--verbose", action="store_true",
                    help="Enable verbose output")
args: Args = parser.parse_args()

messages: list = [types.Content(
    role="user",
    parts=[types.Part(text=args.user_prompt)]
)]


def main() -> None:
    for _ in range(20):
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=messages,
            config=types.GenerateContentConfig(
                tools=[available_functions], system_instruction=system_prompt
            )
        )
        if response.candidates:
            for candidate in response.candidates:
                messages.append(candidate.content)
        if response.usage_metadata is None:
            raise RuntimeError("failed gemini API request")

        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {
                  response.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {
                  response.usage_metadata.candidates_token_count}")

        print("fc:", response.function_calls)
        if response.function_calls:

            function_results: list = []
            for function_call in response.function_calls:
                function_call_result = call_function(
                    function_call, args.verbose)
                if not function_call_result.parts:
                    raise Exception(
                        "Function call result object is missing 'parts'"
                    )
                if not function_call_result.parts[0].function_response:
                    raise Exception(
                        "Function call result object 'parts' is missing 'function_response'"
                    )
                if not function_call_result.parts[0].function_response.response:
                    raise Exception(
                        "Function call result object 'parts[0].function_response' is missing 'response'"
                    )
                function_results.append(function_call_result.parts[0])

                if args.verbose:
                    print(
                        f"-> {
                            function_call_result
                            .parts[0].function_response.response
                        }"
                    )
            messages.append(types.Content(role="user", parts=function_results))
        else:
            print(response.text)
            return

    print("Maximum iterations reached without finishing the task, exiting")
    exit(1)


if __name__ == "__main__":
    main()
