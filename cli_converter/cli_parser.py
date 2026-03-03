import argparse 
from pathlib import Path


class convert_parser:

    # None is like void in other languages, it means that the function does not return anything
    def write_env_file(key: str, value: str) -> None:
        ENV_FILE = Path('.env');
        # Holds every line of the .env file.
        lines = [];

        # Check if the .env file exists. If it does, read its contents into the lines list.
        if(ENV_FILE.exists()):
            lines = ENV_FILE.read_text().splitlines();

        updated = False;
        # loops through every lines in the .env file.
        for i, line in enumerate(lines):
            # Check if the key already exists and update it
            if line.startswith(f"{key}="):
                lines[i] = f"{key}='{value}'";
                updated = True;
                break;
            
        # If the key was not found, add it to the end of the file
        if not updated:
            lines.append(f"{key}='{value}'");

        ENV_FILE.write_text('\n'.join(lines) + '\n');