import pytest
from tools.run_python import run_python
import textwrap

def test_run_python_file_inside_directory_without_args(tmp_path):
    working_directory = tmp_path

    content = textwrap.dedent("""
    import sys

    def main(first_num=None, second_num=None, operator=None) -> None:
        if len(sys.argv) <= 1:
            print("Add argument")
            return

        try:
            expression = " ".join(sys.argv[1:])
            
            first_num, operator, second_num = expression.split()

            first_num = int(first_num)
            second_num = int(second_num)
            
            if operator == "+":
                result = first_num + second_num
            if operator == "-":
                result = first_num - second_num
            if operator == "*":
                result = first_num * second_num
            if operator == "/":
                result = first_num / second_num
            if result is not None:
                print(result)
            else:
                print("Error: Expression is empty or contains only whitespace.")
        except Exception as e:
            print(f"Error: {e}")


    if __name__ == "__main__":
        main()
    """)

    with open(working_directory/"main.py", "w") as file:
        file.write(content)

    expected_result = "STDOUT: Add argument, STDERR: "
    actual_result = run_python(working_directory, "main.py")

    assert actual_result == expected_result


def test_run_python_file_inside_directory_args(tmp_path):
    working_directory = tmp_path

    content = textwrap.dedent("""
    import sys

    def main(first_num=None, operator=None, second_num=None) -> None:
        if len(sys.argv) <= 1:
            print("Add argument")
            return

        try:
            expression = " ".join(sys.argv[1:])

            first_num, operator, second_num = expression.split()

            first_num = int(first_num)
            second_num = int(second_num)

            if operator == "+":
                result = first_num + second_num
            if operator == "-":
                result = first_num - second_num
            if operator == "*":
                result = first_num * second_num
            if operator == "/":
                result = first_num / second_num
            if result is not None:
                print(result)
            else:
                print("Error: Expression is empty or contains only whitespace.")
        except Exception as e:
            print(f"Error: {e}")


    if __name__ == "__main__":
        main()
    """)

    with open(working_directory/"main.py", "w") as file:
        file.write(content)

    expected_result = "STDOUT: 8, STDERR: "
    actual_result = run_python(working_directory, "main.py", ["3 + 5"])

    assert actual_result == expected_result


def test_run_python_file_outside_working_directory(tmp_path):
    working_directory = tmp_path

    expected_result = 'Error: Cannot execute "../main.py" as it is outside the permitted working directory'
    actual_result = run_python(working_directory, "../main.py")

    assert actual_result == expected_result


def test_run_python_file_does_not_exist(tmp_path):
    working_directory = tmp_path

    expected_result = 'Error: "nonexistent.py" does not exist or is not a regular file'
    actual_result = run_python(working_directory, "nonexistent.py")

    assert actual_result == expected_result