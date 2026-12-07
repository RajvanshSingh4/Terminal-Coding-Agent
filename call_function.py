from tools.get_files_info  import schema_get_files_info, get_files_info
from tools.run_python import schema_run_python, run_python
from tools.write_file import schema_write_file, write_file
from tools.get_file_content import schema_get_file_content, get_file_content
import json
from types import SimpleNamespace

llm_available_functions = [schema_get_files_info, schema_get_file_content, schema_write_file, schema_run_python]


working_directory = 'calculator'

available_functions = {
    "get_files_info": get_files_info,
    "get_file_content": get_file_content,
    "run_python": run_python,
    "write_file": write_file
}


def call_function(tool_call, verbose: bool = False) -> dict:
    function_name = tool_call.name
    # print(function_name)
    function_args = json.loads(tool_call.arguments)
    # print(function_args)

    if verbose:
        print(f"- Calling function: {function_name}({function_args})")
    else:
        print(f"- Calling function: {function_name}")

    result = ""

    function_to_call = available_functions.get(function_name)

    if function_to_call is None:
        return {
        "type": "function_call_output",
        "call_id": tool_call.call_id,
        "output": f"Error: Unknown function: {function_name}",
        }

    result = function_to_call(working_directory, **function_args)
    # print(result)

    return {
    "type": "function_call_output",
    "call_id": tool_call.call_id,
    "output": result,
    }

