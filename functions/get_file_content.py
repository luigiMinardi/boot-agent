import os
from config import MAX_CHARS_FILE


def get_file_content(working_directory: str, file_path: str) -> str:
    """
    Return in string a representation of the contents of a given file

    Args:
        working_directory (str): relative path of the "file_path" argument
        file_path (str): file to be read
    Return:
        str: Represents the contents of a given directory or an Error str.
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
