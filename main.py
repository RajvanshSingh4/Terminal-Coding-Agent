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

    max_iter = 20
    memory = [{"role": "user", "content": prompt}]

    if verbose_flag:
        print(f"User Prompt: {prompt}")

    for i in range(0, max_iter):
        try:
            response = client.responses.create(
                model= "gpt-5-nano",
                instructions= system_prompt,
                tools= llm_available_functions,
                input= memory
                )

            memory.extend(response.output)

            function_calls = [item for item in response.output if item.type == "function_call"]
            
            if function_calls:
                for tool_call in function_calls:
                    result_message = call_function(tool_call, verbose_flag)
                    memory.append(result_message)
                    if result_message["output"] == "":
                        raise Exception("Function returned empty output")
                    else:
                        print(f"-> {result_message['output']}")
            else:
                if verbose_flag:
                    print(f"Assistant Output: {response.output_text}")
                    
                    print(f"Input Tokens: {response.usage.input_tokens}")
                    print(f"Output Tokens: {response.usage.output_tokens}")
                    break
                else:
                    print(response.output_text)
                    break    
        except Exception as e:
            return f"Error: {e}"
    else:
        return (f"Maximum iterations ({max_iter}) reached.")
main()