import os
import argparse
from dotenv import load_dotenv
from google import genai
from typing import Protocol
from google.genai import types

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

messages = [types.Content(
    role="user",
    parts=[types.Part(text=args.user_prompt)]
)]


def main() -> None:
    response = client.models.generate_content(
        model="gemini-2.5-flash-lite",
        contents=messages
    )
    if response.usage_metadata is None:
        raise RuntimeError("failed gemini API request")

    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {
              response.usage_metadata.candidates_token_count}")
    print(response.text)


if __name__ == "__main__":
    main()
