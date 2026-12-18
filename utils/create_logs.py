import logging
import os
from pathlib import Path


def get_project_root() -> Path:
    return Path(__file__).parent.parent


def logger():
    root_directory = get_project_root()
    logs_dir = os.path.join(root_directory, 'logs')
    logs_file_path = os.path.join(logs_dir, 'logs.txt')

    # Ensure logs directory exists
    os.makedirs(logs_dir, exist_ok=True)
    # Opening with "w" immediately truncates/clears the existing file
    with open(logs_file_path, "w", encoding="utf-8"):
        pass
    # Clear any existing handlers to avoid conflicts
    logging.getLogger().handlers.clear()

    # Configure logging
    logging.basicConfig(
        filename=logs_file_path,
        level=logging.INFO,
        format='%(asctime)s: %(levelname)s: %(message)s',
        datefmt='%m/%d/%Y %I:%M:%S %p',
        filemode='a',
        force=True
    )
    print(f'Log file path: {logs_file_path}')
    return logging.getLogger()
