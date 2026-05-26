import os
from config import MAX_CHARS_FILE

from google.genai import types


def get_file_content(working_directory: str, file_path: str) -> str:
    """
    Return in string a representation of the contents of a given file

    Args:
        working_directory (str): relative path of the "file_path" argument
        file_path (str): file to be read
    Return:
        str: Represents the contents of a given file or an Error str.
    """
    absolute = os.path.abspath(working_directory)
    target = os.path.normpath(os.path.join(absolute, file_path))
    if not os.path.isfile(target):
        return f'Error: File not found or is not a regular file: "{file_path}"'

    is_valid_target = os.path.commonpath([absolute, target]) == absolute
    if not is_valid_target:
        return f'Error: Cannot read "{
            file_path}" as it is outside the permitted working directory'

    return_str: str
    try:
        with open(target, "r") as f:
            return_str = f.read(MAX_CHARS_FILE)
            if f.read(1):
                return_str += f'[...File "{file_path}" truncated at {
                    MAX_CHARS_FILE} characters]'
    except Exception as e:
        return_str = f"\n  Error: {e}"

    return return_str


schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Return the contents of a given file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file you want to read, relative to the working directory",
            ),
        },
        required=["file_path"]
    ),
)
