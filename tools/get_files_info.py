import os

schema_get_files_info = {
    "type": "function",
    "name": "get_files_info",
    "description": "Lists files and directories in a specified directory, including their sizes and whether each entry is a directory. Defaults to the working directory if no directory is specified.",
    "parameters": {
        "type": "object",
        "properties": {
            "directory": {
                "type": "string",
                "description": "Directory to list, relative to the working directory. Defaults to the working directory itself."
            }
        },
        "additionalProperties": False
    },
    "strict": False
}


def get_files_info(working_directory, directory="."):
    abs_working_dir = os.path.abspath(working_directory)
    # print(abs_working_dir)
    abs_dir = os.path.abspath(os.path.join(working_directory, directory))
    # print(abs_dir)

    try:
        common_path = os.path.commonpath([abs_working_dir, abs_dir])
        # print(common_path)
    except ValueError:
        return "Error: Cannot access outside working directory"

    if common_path != abs_working_dir:
        return f"Error: {directory} is not in the working directory"

    if not os.path.exists(abs_dir):
        return f"Error: {directory} is not in the working directory"

    final_response = ""
    if os.path.isdir(abs_dir):
        contents = os.listdir(abs_dir)
        for content in contents:
            final_response += (f"- {content}: {os.path.getsize(os.path.join(abs_dir, content))} bytes, is_dir= {os.path.isdir(os.path.join(abs_dir, content))}\n")
    else:
        final_response += (f"- {os.path.basename(abs_dir)}: {os.path.getsize(abs_dir)} bytes, is_dir= {os.path.isdir(abs_dir)}\n")
    return final_response