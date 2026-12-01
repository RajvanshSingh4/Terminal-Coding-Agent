import os

def get_file_info(working_directory, directory=None):
    abs_working_dir = os.path.abspath(working_directory)
    if directory is None:
        abs_dir = abs_working_dir
    else:
        abs_dir = os.path.abspath(directory)

    if not os.path.commonpath([abs_working_dir, abs_dir]):
        return f"Error: {directory} is not in the directory"

    if os.path.isdir(abs_dir):
        contents = os.listdir(abs_dir)
        for content in contents:
            print(f"- {content}: {os.path.getsize(os.path.join(abs_dir, content))} bytes, is_dir={os.path.isdir(os.path.join(abs_dir, content))}")
    else:
        print(f"- {os.path.basename(abs_dir)}: {os.path.getsize(abs_dir)} bytes, is_dir= {os.path.isdir(abs_dir)}")

get_file_info('../calculator', '../calculator/main.py')