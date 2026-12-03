import pytest
from tools.get_file_content import get_file_content
from config import MAX_CHARS


def test_get_file_content_normal_file(tmp_path):
    working_dir = tmp_path

    file = working_dir/"lorem.txt"
    file.write_text("Hello World", encoding="utf-8")

    expected_result = "Hello World"
    actual_result = get_file_content(working_dir, file)

    assert actual_result == expected_result


def test_get_file_content_large_file(tmp_path):
    working_dir = tmp_path
    
    file = working_dir/"lorem.txt"
    file.write_text("A" * 20000, encoding="utf-8")

    expected_result = 10000 + len(f'[...File "{file}" truncated at {MAX_CHARS} characters]')
    actual_result = len(get_file_content(working_dir, file))

    assert actual_result == expected_result


def test_get_file_content_empty_file(tmp_path):
    working_dir = tmp_path
        
    file = (working_dir/"lorem.txt").touch()

    expected_result = ""
    actual_result = get_file_content(working_dir, "lorem.txt")

    assert actual_result == expected_result


def test_get_file_content_file_outside_working_directory(tmp_path):
    working_dir = tmp_path
        
    expected_result = 'Cannot read "/bin" as its outside the permitted working directory'
    actual_result = get_file_content(working_dir, "/bin")

    assert actual_result == expected_result

def test_get_file_content_not_a_file(tmp_path):
    working_dir = tmp_path

    dir1 = working_dir/"pkg"
    dir1.mkdir()

    expected_result = f'Error: File not found or is not a regular file: "{dir1}"'
    actual_result = get_file_content(working_dir, dir1)

    assert actual_result == expected_result