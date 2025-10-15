import os

def get_file_content(working_directory, file_path):
    abs_working_dir = os.path.abspath(working_directory)
    target_file_path = os.path.abspath(os.path.join(working_directory, file_path))
    print(target_file_path)
    MAX_CHARS = 10000

    if not target_file_path.startswith(abs_working_dir):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    
    if not os.path.isfile(target_file_path):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    
    try:
        with open(target_file_path, "r") as f:
            file_content_string = f.read()

        if len(file_content_string) > MAX_CHARS:
            file_content_string = file_content_string[:MAX_CHARS] + f'...File "{file_path}" truncated at 10000 characters'
        
        return file_content_string
    except Exception as e:
            return f"Error reading the file: {e}"