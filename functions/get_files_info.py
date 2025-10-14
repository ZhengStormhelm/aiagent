import os

def get_files_info(working_directory, directory="."):
    abs_working_dir = os.path.abspath(working_directory)
    target_dir = os.path.abspath(os.path.join(working_directory, directory))

    if not target_dir.startswith(abs_working_dir):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

    if not os.path.isdir(target_dir):
        return f'Error: "{directory}" is not a directory'

    try:
        content_list = os.listdir(target_dir)
        contents = []

        for content in content_list:
            # if content.startswith("__"):
            #     continue
            
            content_path = os.path.join(target_dir, content)
            contents.append(
                f"- {content}: file_size={os.path.getsize(content_path)}, is_dir={not os.path.isfile(content_path)}"
            )
    
        return "\n".join(contents)
    except Exception as e:
        return f"Error listing files: {e}"
