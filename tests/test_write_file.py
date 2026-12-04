from tools.write_file import write_file
import pytest

def test_write_file_overwrites_existing_file(tmp_path):
    working_directory = tmp_path

    file_path = working_directory/"lorem.txt"
    file_path.write_text("A" * 1000, encoding="utf-8")

    expected_result = "wait, this isn't lorem ipsum"

    actual_result = ""
    write_file(working_directory, "lorem.txt", "wait, this isn't lorem ipsum")

    with open(file_path, "r") as file:
        actual_result += file.read()

    assert actual_result == expected_result


def test_write_file_creates_new_file(tmp_path):
    working_directory = tmp_path

    expected_result = "wait, this isn't lorem ipsum"

    actual_result = ""
    write_file(working_directory, "lorem.txt", "wait, this isn't lorem ipsum")

    abs_file_path = working_directory/"lorem.txt"
    with open(abs_file_path, "r") as file:
        actual_result += file.read()

    assert actual_result == expected_result

    
def test_write_file_creates_file_in_existing_subdirectory(tmp_path):
    working_directory = tmp_path
    
    dir1 = working_directory/"pkg"
    dir1.mkdir()

    expected_result = "lorem ipsum dolor sit amet"

    actual_result = ""

    write_file(working_directory, "pkg/morelorem.txt", "lorem ipsum dolor sit amet")

    abs_file_path = dir1/"morelorem.txt"
    with open(abs_file_path, "r") as file:
        actual_result += file.read()

    assert actual_result == expected_result


def test_write_file_creates_missing_parent_directories(tmp_path):
    working_directory = tmp_path

    expected_result = "lorem ipsum dolor sit amet"

    actual_result = ""

    write_file(working_directory, "pkg/morelorem.txt", "lorem ipsum dolor sit amet")

    abs_file_path = working_directory/"pkg/morelorem.txt"
    with open(abs_file_path, "r") as file:
        actual_result += file.read()

    assert actual_result == expected_result


def test_write_file_passing_a_directory_in_the_file_path(tmp_path):
    working_directory = tmp_path
        
    dir1 = working_directory/"pkg"
    dir1.mkdir()

    expected_result = 'Error: Cannot write to "pkg" as it is a directory'

    actual_result = write_file(working_directory, "pkg", "lorem ipsum dolor sit amet")

    assert actual_result == expected_result


def test_write_file_path_outside_working_directory(tmp_path):
    working_directory = tmp_path

    expected_result = f'Error: Cannot write to "/tmp/temp.txt" as it is outside the permitted working directory'

    actual_result = write_file(working_directory, "/tmp/temp.txt", "lorem ipsum dolor sit amet")

    assert actual_result == expected_result