import os


def get_files_info(working_directory: str, directory: str = ".") -> str:
    """
    Return in string a representation of the contents of a given directory

    Args:
        working_directory (str): relative path from the "directory" argument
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


if __name__ == "__main__":
    print(get_files_info("."))
