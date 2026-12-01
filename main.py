import os
from dotenv import load_dotenv
import sys
import argparse
from openai import OpenAI

def main():
    load_dotenv()

    OPENAI_KEY = os.getenv('OPENAI_API_KEY')

    client = OpenAI(api_key=OPENAI_KEY)

    # print(sys.argv)
    verbose_flag = False

    if len(sys.argv) < 2:
        print("I need a prompt!")
        return
    if len(sys.argv) == 3 and sys.argv[2] == "--verbose":
        verbose_flag = True
        print("Verbose mode enabled!")

    prompt = sys.argv[1]

    conversation = client.conversations.create()
    # print(conversation.id)

    response = client.responses.create(
    model= "gpt-5-nano",
    conversation=conversation.id,
    input=prompt
    )

    if not verbose_flag:
        print(response.output_text)
    else:
        print(f"User Prompt: {prompt}\nAssistant Output: {response.output_text}\nInput Tokens: {response.usage.input_tokens}\nOutput Tokens: {response.usage.output_tokens}")

main()