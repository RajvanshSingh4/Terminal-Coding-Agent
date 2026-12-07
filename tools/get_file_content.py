import os
from config import MAX_CHARS

schema_get_file_content = {
    "type": "function",
    "name": "get_file_content",
    "description": "Reads and returns the content of a specified file relative to the working directory.",
    "parameters": {
        "type": "object",
        "properties": {
            "file_path": {
                "type": "string",
                "description": "Path of the file to read, relative to the working directory."
            }
        },
        "required": ["file_path"],
        "additionalProperties": False
    },
    "strict": False
}


def get_file_content(working_directory, file_path):
    abs_working_dir = os.path.abspath(working_directory)
    abs_file_path = os.path.abspath(os.path.join(working_directory, file_path))
    # print(abs_file_path)

    common_path = os.path.commonpath([abs_working_dir, abs_file_path])

    if common_path != abs_working_dir:
        return  f'Cannot read "{file_path}" as its outside the permitted working directory'

    if not os.path.exists(abs_file_path):
        return f'Cannot read "{file_path}" as its outside the permitted working directory'

    if not os.path.isfile(abs_file_path):
        return f'Error: File not found or is not a regular file: "{file_path}"'

    contents = ""
    try:
        with open(abs_file_path, "r") as file:
            contents += file.read(MAX_CHARS)
            if file.read(1):
                contents += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
    except Exception as e:
        return f"Error: {e}"          

    return contents