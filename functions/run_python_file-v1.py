#run_python_file.py

import os
import sys
import subprocess
from pathlib import Path

def run_python_file(working_directory, file_path, args=[]):
    abs_working_directory = Path(working_directory).resolve()
    abs_file_path = (abs_working_directory / file_path).resolve()
    
    try:
        abs_file_path.relative_to(abs_working_directory)
    except ValueError:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

    # Check if the path ends with .py
    if not abs_file_path.suffix == '.py':
        return f'Error: "{file_path}" is not a Python file.'

    # Check if the path exists at all
    if not abs_file_path.exists():
        return f'Error: File "{file_path}" not found'

    # Now check if it's a file (we already know it exists)
    if not abs_file_path.is_file():
        return f'Error: Path is not a regular file: "{file_path}"'

    # Now we can attempt to run the Python file
    python_executable = sys.executable
    command = [python_executable, str(abs_file_path)] + args

    # try to execute the file and capture output
    try:
        completed_process = subprocess.run(command,
                                           capture_output=True,
                                           text=True,
                                           check=False,  # Set check=False to handle non-zero exit codes manually
                                           cwd=abs_working_directory,
                                           timeout=30)
        
        # separate stdout and stderr
        stdout_output = f"STDOUT:\n{completed_process.stdout}" if completed_process.stdout else ""
        stderr_output = f"STDERR:\n{completed_process.stderr}" if completed_process.stderr else ""

        # Handle non-zero exit code
        if completed_process.returncode != 0:
            return_code_message = f"\nProcess exited with code {completed_process.returncode}"
            return stdout_output + stderr_output + return_code_message

        # Handle no output
        if not stdout_output and not stderr_output:
            return "No output produced."

        # Return combined output for success
        return stdout_output + stderr_output

    except FileNotFoundError:
        return f'Error: Python executable not found.'
    except subprocess.TimeoutExpired:
        return f'Error: Execution of "{file_path}" timed out after 30 seconds.'
    except Exception as e:
        return f"Error: executing Python file: {e}"