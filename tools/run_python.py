import os
import subprocess

schema_run_python = {
    "type": "function",
    "name": "run_python",
    "description": "Executes a Python file within the permitted working directory and returns its standard output and error information.",
    "parameters": {
        "type": "object",
        "properties": {
            "file_path": {
                "type": "string",
                "description": "Path of the Python file to execute, relative to the working directory."
            },
            "args": {
                "type": "array",
                "items": {
                    "type": "string"
                },
                "description": "Command-line arguments to pass to the Python file. Each argument must be a separate string. For example, use ['3 + 5'] to pass a calculator expression as one argument."
            }
        },
        "required": ["file_path"],
        "additionalProperties": False
    },
    "strict": False
}


def run_python(working_directory, file_path, args=None):
    try:
        abs_working_dir = os.path.abspath(working_directory)
        # print(abs_working_dir)
        abs_file_path = os.path.abspath(os.path.join(working_directory, file_path))
        # print(abs_file_path)

        common_path = os.path.commonpath([abs_working_dir, abs_file_path])

        if common_path != abs_working_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.exists(abs_file_path) and not os.path.isfile(abs_file_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if not abs_file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", abs_file_path]

        if args != None:
            command.extend(args)

        result = subprocess.run((command), timeout=30, capture_output=True, text=True)

        if result.returncode != 0:
            return f"Process exited with code {result.returncode}"
        if not result.stdout and not result.stderr:
            return "No output produced"
        else:
            return f"STDOUT: {result.stdout.strip()}, STDERR: {result.stderr.strip()}"
    except Exception as e:
        return f"Error: executing Python file: {e}" 