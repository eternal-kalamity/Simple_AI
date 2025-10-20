#write_file.py
import os
from google.genai import types
from pathlib import Path

def write_file(working_directory, file_path, content):
    abs_working_directory = Path(working_directory).resolve()
    abs_file_path = (abs_working_directory / file_path).resolve()

    # Robust path validation using pathlib
    try:
        abs_file_path.relative_to(abs_working_directory)
    except ValueError:
        print(f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory')
        return False

    try:
        # Ensure the parent directory exists
        abs_file_path.parent.mkdir(parents=True, exist_ok=True)

        with open(abs_file_path, 'w') as file:
            file.write(content)
        return True

    except (PermissionError, FileNotFoundError) as e:
        print(f'Error writing to file "{file_path}": {e}')
        return False
    except Exception as e:
        print(f'An unexpected error occurred while writing to file "{file_path}": {e}')
        return False
    

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes content to a file within the working directory. Creates the file if it doesn't exist.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to write, relative to the working directory.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content to write to the file",
            ),
        },
        required=["file_path", "content"],
    ),
)
