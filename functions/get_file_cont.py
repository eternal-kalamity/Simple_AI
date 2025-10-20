import os
from google.genai import types
from pathlib import Path
from .config import MAX_FILE_SIZE_LIMIT

def get_file_content(working_directory, file_path):
    abs_working_directory = Path(working_directory).resolve()
    abs_file_path = (Path(working_directory) / file_path).resolve()

    # Check if the target file is within the working directory
    if not str(abs_file_path).startswith(str(abs_working_directory)):
        print(f'Error: Cannot read "{file_path}" as it is outside the permitted working directory.')
        return None

    try:
        # Check if the path is a file and exists
        if not abs_file_path.is_file():
            print(f'Error: Path is not a regular file: "{file_path}"')
            return None
        
        with open(abs_file_path, 'r') as file:
            content = file.read(MAX_FILE_SIZE_LIMIT + 1) # Read one more character than the limit
            
            if len(content) > MAX_FILE_SIZE_LIMIT:
                truncated_content = content[:MAX_FILE_SIZE_LIMIT]
                message = f"[...File \"{file_path}\" truncated at {MAX_FILE_SIZE_LIMIT} characters]"
                return truncated_content + message
            else:
                return content

    except FileNotFoundError:
        print(f'Error: File not found: "{file_path}"')
        return None
    except Exception as e:
        print(f'Error reading file "{file_path}": {e}')
        return None
    
    

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description=f"Reads and returns the first {MAX_FILE_SIZE_LIMIT} characters of the content from a specified file within the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file whose content should be read, relative to the working directory.",
            ),
        },
        required=["file_path"],
    ),
)