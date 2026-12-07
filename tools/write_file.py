import os

schema_write_file = {
    "type": "function",
    "name": "write_file",
    "description": "Writes the provided content to a specified file relative to the working directory. Creates missing parent directories if necessary.",
    "parameters": {
        "type": "object",
        "properties": {
            "file_path": {
                "type": "string",
                "description": "Path of the file to write to, relative to the working directory."
            },
            "content": {
                "type": "string",
                "description": "Text content to write into the file."
            }
        },
        "required": ["file_path", "content"],
        "additionalProperties": False
    },
    "strict": False
}


def write_file(working_directory, file_path, content):
    abs_working_dir = os.path.abspath(working_directory)
    abs_dir = os.path.abspath(os.path.join(working_directory, file_path))

    common_path = os.path.commonpath([abs_working_dir, abs_dir])

    if common_path != abs_working_dir:
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

    if os.path.isdir(abs_dir):
        return f'Error: Cannot write to "{file_path}" as it is a directory'

    parent_directory = os.path.dirname(abs_dir)
    try:
        os.makedirs(parent_directory, exist_ok=True)
    except Exception as e:
        return f"Error: {e}"

    try:
        with open(abs_dir, "w") as file:
            file.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f"Error: {e}"