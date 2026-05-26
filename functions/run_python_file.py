import os
import subprocess

from google.genai import types


def run_python_file(
    working_directory: str,
    file_path: str,
    args: list[str] | None = None
) -> str:
    """
    Run the content of a given python file with the given arguments

    Args:
        working_directory (str): relative path of the "file_path" argument
        file_path (str): file to be run
        args (list[str]): arguments for the python command (default to None)
    Return:
        str: The exit code and STDOUT/STDERR of the file or an Error str.
    """
    absolute = os.path.abspath(working_directory)
    target = os.path.normpath(os.path.join(absolute, file_path))
    if not os.path.isfile(target):
        return f'Error: "{file_path}" does not exist or is not a regular file'

    is_valid_target = os.path.commonpath([absolute, target]) == absolute
    if not is_valid_target:
        return f'Error: Cannot execute "{
            file_path}" as it is outside the permitted working directory'

    if not file_path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file'

    return_str: str = ""
    try:
        command = ["python", target]
        if args:
            command.extend(args)

        res = subprocess.run(command, capture_output=True,
                             text=True, timeout=30)

        if res.returncode != 0:
            return_str += "\nProcess exited with code X"

        if res.stdout is None and res.stderr is None:
            return_str += "\nNo output produced"
        if res.stdout:
            return_str += f"\nSTDOUT: {res.stdout}"
        if res.stderr:
            return_str += f"\nSTDERR: {res.stderr}"
    except Exception as e:
        return_str += f"\n Error: executing Python file: {e}"

    return return_str


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Run the content of a given python file with the given argument in a python subprocess",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the python file you want to execute, relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="List of arguments for the python command line (cli), default to None",
                items=types.Schema(
                    type=types.Type.STRING,
                    description="Argument for the python cli, example --help"
                )
            ),
        },
        required=["file_path"]
    ),
)
