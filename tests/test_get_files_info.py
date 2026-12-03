import pytest
from tools.get_files_info import get_files_info
import os

def test_get_files_info_existing_file(tmp_path):
    working_dir = tmp_path

    # Creating files inside the working directory
    (working_dir/"empty1.py").touch()
    (working_dir/"empty2.py").touch()

    # Creating a directory inside the working directory
    (working_dir/"pkg").mkdir()

    result_hoping = "- empty1.py: 0 bytes, is_dir= False\n"
    actual_result = get_files_info(working_dir, "empty1.py")

    assert actual_result == result_hoping


def test_get_files_info_existing_directory(tmp_path):
    working_dir = tmp_path

    # Creating a directory inside the working directory
    pkg = (working_dir/"pkg")
    pkg.mkdir()

    # Adding files to the subdirectory
    (pkg/"pkg_empty1.py").touch()
    (pkg/"pkg_empty2.py").touch()

    file1 = "- pkg_empty1.py: 0 bytes, is_dir= False\n"
    file2 = "- pkg_empty2.py: 0 bytes, is_dir= False\n"
    actual_result = get_files_info(working_dir, "pkg")

    assert file1 and file2 in actual_result


def test_get_files_info_no_directory_supplied(tmp_path):
    working_dir = tmp_path

    # Creating files inside the working directory
    (working_dir/"empty1.py").touch()
    (working_dir/"empty2.py").touch()

    # Creating a directory inside the working directory
    pkg = (working_dir/"pkg")
    pkg.mkdir()

    file1 = "- empty1.py: 0 bytes, is_dir= False\n"
    file2 = "- empty2.py: 0 bytes, is_dir= False\n"
    dir1 = "- pkg: 0 bytes, is_dir= True\n"
    actual_result = get_files_info(working_dir)

    assert file1 and file2 and dir1 in actual_result


def test_get_files_info_suppling_root(tmp_path):
    working_dir = tmp_path

    # Creating files inside the working directory
    (working_dir/"empty1.py").touch()
    (working_dir/"empty2.py").touch()

    # Creating a directory inside the working directory
    pkg = (working_dir/"pkg")
    pkg.mkdir()

    file1 = "- empty1.py: 0 bytes, is_dir= False\n"
    file2 = "- empty2.py: 0 bytes, is_dir= False\n"
    dir1 = "- pkg: 0 bytes, is_dir= True\n"
    actual_result = get_files_info(working_dir, ".")

    assert file1 and file2 and dir1 in actual_result


def test_get_files_info_outside_working_directory(tmp_path):
    working_dir = tmp_path

    # Creating files inside the working directory
    (working_dir/"empty1.py").touch()
    (working_dir/"empty2.py").touch()

    # Creating a directory inside the working directory
    pkg = (working_dir/"pkg")
    pkg.mkdir()

    expected_result = f"Error: /bin is not in the working directory"
    actual_result = get_files_info(working_dir, "/bin")

    assert actual_result == expected_result


def test_get_files_info_outside_working_directory2(tmp_path):
    working_dir = tmp_path

    # Creating files inside the working directory
    (working_dir/"empty1.py").touch()
    (working_dir/"empty2.py").touch()

    # Creating a directory inside the working directory
    pkg = (working_dir/"pkg")
    pkg.mkdir()

    expected_result = f"Error: ../ is not in the working directory"
    actual_result = get_files_info(working_dir, "../")

    assert actual_result == expected_result