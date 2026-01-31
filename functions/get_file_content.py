import os
from config import MAX_CHARS

def get_files_content(working_directory, file_path):
    try:
        print("starting function")
        working_directory_abs = os.path.abspath(working_directory)
        print(f"working_directory_abs: {working_directory_abs}")
        target_file = os.path.normpath(os.path.join(working_directory_abs, file_path))
        print(f"target_file: {target_file}")

        valid_target_file = os.path.commonpath([working_directory_abs, target_file]) == working_directory_abs
        if not valid_target_file:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_file):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        print("passed checks")
        with open (target_file, 'r') as f:
            print("opened file")
            file_contents = f.read(MAX_CHARS)
        # After reading the first MAX_CHARS...
            if f.read(1):
                file_contents += f'[...File "{target_file}" truncated at {MAX_CHARS} characters]'
        return file_contents
    except Exception as e:
        return f'Error: {e}'