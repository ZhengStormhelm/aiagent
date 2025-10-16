import os

def write_file(working_directory, file_path, content):
    abs_working_dir = os.path.abspath(working_directory)
    target_file_path = os.path.abspath(os.path.join(working_directory, file_path))

    if not target_file_path.startswith(abs_working_dir):
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

    try:
        if not os.path.exists(target_file_path):
            try:
                open(target_file_path, "x")
            except Exception as e:
                return f"Error: creating directory: {e}"
        
        if os.path.isdir(target_file_path):
            

        with open(target_file_path, "w") as f:
            result = f.write(content)
        if result:
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        return f"Error reading the file: {e}"