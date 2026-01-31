import os
import subprocess

def run_python_file(working_directory, file_path, args=None):
    try:
        working_directory_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_directory_abs, file_path))

        valid_target_file = os.path.commonpath([working_directory_abs, target_file]) == working_directory_abs
        if not valid_target_file:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_file):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        result = subprocess.run(
            ["python", target_file],
            capture_output=True,
            text=True,
            cwd=working_directory_abs,
            timeout=10
        )

        if result.returncode != 0:
            return f'Error executing file: {result.stderr.strip()}'

        return result.stdout.strip()

    except Exception as e:
        return f'Error: {e}'