import os
from dotenv import load_dotenv
import sys
import argparse
from openai import OpenAI
from prompts import system_prompt
from call_function import llm_available_functions, call_function
import json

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
    instructions=system_prompt,
    conversation=conversation.id,
    tools=llm_available_functions,
    input=prompt
    )

    # print(conversation.id)
    # items = client.conversations.items.list(conversation_id=conversation.id)
    # print(items.data)

    function_calls = [item for item in response.output if item.type == "function_call"]
    
    if not verbose_flag:
        if function_calls:
            for tool_call in function_calls:
                result_message = call_function(tool_call, verbose_flag)
                if result_message["content"] == "":
                    raise Exception("Function returned empty output")
                else:
                    print(f"-> {result_message['content']}")
        else:
            print(response.output_text)
    else:
        print(f"User Prompt: {prompt}")
              
        if function_calls:
            for tool_call in function_calls:
                result_message = call_function(tool_call, verbose_flag)
                if result_message["content"] == "":
                    raise Exception("Function returned empty output")
                else:
                    print(f"-> {result_message['content']}")
        else:
            print(f"Assistant Output: {response.output_text}")

        print(f"Input Tokens: {response.usage.input_tokens}")
        print(f"Output Tokens: {response.usage.output_tokens}")

main()