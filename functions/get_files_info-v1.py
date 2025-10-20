import os
from pathlib import Path

def get_files_info(working_directory, directory="."):
    files_info = []

    # Get the absolute paths to compare against
    abs_working_directory = os.path.abspath(working_directory)
    abs_directory_path = os.path.abspath(os.path.join(working_directory, directory))

    # Check if the target directory is within the working directory
    if os.path.commonpath([abs_working_directory, abs_directory_path]) != abs_working_directory:
        #print(f"Result for '{directory}' directory:")
        print(f"    Error: Cannot list '{directory}' as it is outside the permitted working directory.")
        return files_info

    try:
        with os.scandir(abs_directory_path) as entries:
            for entry in entries:
                # Filter for directories and files ending with .py
                if entry.is_dir() or entry.name.endswith('.py'):
                    file_size = entry.stat().st_size if entry.is_file() else 0
                    is_dir = entry.is_dir()
                    
                    files_info.append({
                        "name": entry.name,
                        "file_size": file_size,
                        "is_dir": is_dir
                    })
    except Exception as e:
        print(f"Error accessing directory {abs_directory_path}: {e}")

    return files_info

def print_files_info(files_info):
    for info in files_info:
        print(f"- {info['name']}: file_size={info['file_size']} bytes, is_dir={info['is_dir']}")
