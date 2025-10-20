
from functions.get_files_info import get_files_info, print_files_info
from functions.get_file_cont import get_file_content
from functions.config import MAX_FILE_SIZE_LIMIT
from functions.write_file import write_file
from functions.run_python_file import run_python_file

# List of test cases: (name, working_directory, directory_path)
test_cases = [
#    ("Result for current directory:", "calculator", "."),
#    ("Result for 'pkg' directory:", "calculator", "pkg"),
#    ("Result for '/bin' directory:", "calculator", "/bin"),
#    ("Result for '../' directory:", "calculator", "../")

#    ("calculator", "main.py"),
#    ("calculator", "pkg/calculator.py"),
#    ("calculator", "/bin/cat"),
#    ("calculator", "pkg/does_not_exist.py")

#    ("calculator", "lorem.txt", "wait, this isn't lorem ipsum"),
#    ("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"),
#    ("calculator", "/tmp/temp.txt", "this should not be allowed")

    ("calculator", "main.py"),
    ("calculator", "main.py", ["3 + 5"]),
    ("calculator", "tests.py"),
    ("calculator", "../main.py"),
    ("calculator", "nonexistent.py"),
    ("calculator", "lorem.txt")
]

#for name, working_directory, directory_path in test_cases:
#    print(f"\n{name}")
#    files_info = get_files_info(working_directory, directory_path)
#    if files_info:
#        print_files_info(files_info)
        
#for working_directory, file_path in test_cases:
#    results = get_file_content(working_directory, file_path)
#    print(results)
    
#for working_directory, file_path, content in test_cases:
#    success = write_file(working_directory, file_path, content)
#    print(f'Write to "{file_path}" in "{working_directory}": {"Success" if success else "Failed"}')
#    if success:
#        print(f"Successfully wrote to \"{file_path}\" ({len(content)} characters written)")

for working_directory, file_path, *args in test_cases:
    result = run_python_file(working_directory, file_path, args[0] if args else [])
    print(f'\nRunning "{file_path}" in "{working_directory}":\n{result}')