import os
from google.genai import types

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

        with open(target_file_path, "w") as f:
            result = f.write(content)
        if result:
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        return f"Error reading the file: {e}"

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Overwrite the content of the specified file with the given argument, the path of the file is constrained to the working directory.Creates the file if it doesn't exist.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path of the specified file, relative to the working directory.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The argument that is used to overwrite the content of the specified file",
            ),
        },
        required=["file_path", "content"],
    ),
)