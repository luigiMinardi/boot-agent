import os

from google.genai import types


def get_files_info(working_directory: str, directory: str = ".") -> str:
    """
    Return in string a representation of the contents of a given directory

    Args:
        working_directory (str): relative path of the "directory" argument
        directory (str): root directory to get files, default to current (".")
    Return:
        str: Represents the contents of a given directory or an Error str.
    """
    absolute = os.path.abspath(working_directory)
    target = os.path.normpath(os.path.join(absolute, directory))
    if not os.path.isdir(target):
        return f'Error: "{directory}" is not a directory'

    return_str = f"Result for '{directory}' directory:"
    if directory == ".":
        return_str = "Result for current directory:"

    is_valid_target = os.path.commonpath([absolute, target]) == absolute
    if not is_valid_target:
        return return_str + f'\n    Error: Cannot list "{
            directory}" as it is outside the permitted working directory'

    try:
        target_ls_a = os.listdir(target)
        for i in target_ls_a:
            return_str += f"\n    - {i}: file_size={
                os.path.getsize(os.path.join(target, i))} bytes, is_dir={
                os.path.isdir(os.path.join(target, i))}"
    except Exception as e:
        return_str += f"\n  Error: {e}"

    return return_str


schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)

if __name__ == "__main__":
    print(get_files_info("."))
