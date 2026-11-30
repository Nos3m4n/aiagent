import os
import argparse
import sys
from typing import cast

from dotenv import load_dotenv
from openai import OpenAI
from openai.types.chat import ChatCompletionMessageParam

from call_function import available_functions, call_function
from config import MAX_ITERATIONS
from prompts import system_prompt


def main() -> None:
    parser = argparse.ArgumentParser(description="Chatbot")
    _ = parser.add_argument("user_prompt", type=str, help="User prompt")
    _ = parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    user_prompt = cast(str, args.user_prompt)
    verbose = cast(bool, args.verbose)

    _ = load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")
    if not api_key:
        raise RuntimeError("OPENROUTER_API_KEY environment variable not set")

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )

    messages: list[ChatCompletionMessageParam] = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt}
    ]

    if verbose:
        print(f"User prompt: {user_prompt}\n")

    for _ in range(MAX_ITERATIONS):
        final_response = generate_content(client, messages, verbose)
        if final_response is not None:
            print("Final response:")
            print(final_response)
            return

    print(f"Error: no final response after {MAX_ITERATIONS} iterations")
    sys.exit(1)

def generate_content(client: OpenAI, messages: list[ChatCompletionMessageParam], verbose: bool) -> str | None:
    """Run one model turn. Return the final text, or None if tools were called."""
    response = client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
        tools=available_functions,
        temperature=0,
    )

    if not response.usage:
        raise RuntimeError("API response appears to be malformed")

    if verbose:
        print("Prompt tokens:", response.usage.prompt_tokens)
        print("Response tokens:", response.usage.completion_tokens)

    message = response.choices[0].message
    # The SDK accepts its own message object here, but the type hints don't
    messages.append(cast(ChatCompletionMessageParam, cast(object, message)))

    if not message.tool_calls:
        return message.content or "(the model returned an empty response)"

    for tool_call in message.tool_calls:
        # Skip non-function (custom) tool calls, which have no .function
        if tool_call.type != "function":
            continue
        result_message = call_function(tool_call, verbose)
        if not result_message["content"]:
            raise RuntimeError(f"Empty result from function: {tool_call.function.name}")
        if verbose:
            print(f"-> {result_message['content']}")
        messages.append(result_message)

    return None

if __name__ == "__main__":
    main()
