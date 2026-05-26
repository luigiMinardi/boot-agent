import os

from google.genai import types


def write_file(working_directory: str, file_path: str, content: str) -> str:
    """
    Overwrite the content of a given file with the given new content

    Args:
        working_directory (str): relative path of the "file_path" argument
        file_path (str): file to be written
        content (str): new content that will replace the file content
    Return:
        str: Represents the new content of a given file or an Error str.
    """
    absolute = os.path.abspath(working_directory)
    target = os.path.normpath(os.path.join(absolute, file_path))
    if os.path.isdir(target):
        return f'Error: Cannot write to "{file_path}" as it is a directory'

    is_valid_target = os.path.commonpath([absolute, target]) == absolute
    if not is_valid_target:
        return f'Error: Cannot write to "{
            file_path}" as it is outside the permitted working directory'

    return_str: str
    try:
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w") as f:
            f.write(content)
            return_str = f'Successfully wrote to "{
                file_path}" ({len(content)} characters written)'

    except Exception as e:
        return_str = f"\n  Error: {e}"

    return return_str


schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Overwrite the content of a given file with the given new content",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the python file you want to execute, relative to the working directory",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content that will replace whatever was in the file before",
            ),
        },
        required=["file_path"]
    ),
)
