import json
import os
from pathlib import Path


def get_project_root() -> Path:
    return Path(__file__).parent.parent


def get_test_data(test_name):
    root_directory = get_project_root()
    test_data_file_path = os.path.join(root_directory, 'data', 'test_data.json')
    with open(test_data_file_path, 'r') as f:
        data = json.load(f)
        test_data = data[test_name]
        print(f'Test Data for {test_name} is: {test_data}')
    return test_data


def get_user_data(user_name):
    root_directory = get_project_root()
    user_data_file_path = os.path.join(root_directory, 'data', 'user_data.json')
    with open(user_data_file_path, 'r') as f:
        data = json.load(f)
        user_data = data[user_name]
        print(f'User Data for {user_name} is: {user_data}')
    return user_data


def get_credentials_data(environment):
    root_directory = get_project_root()
    credentials_file_path = os.path.join(root_directory, 'config', 'env_data.json')
    with open(credentials_file_path, 'r') as f:
        data = json.load(f)
        env_data = data['UI'][environment]
        print(f'Environment information for {environment} is: {env_data}')
    return env_data


def get_api_credentials_data(environment):
    root_directory = get_project_root()
    credentials_file_path = os.path.join(root_directory, 'config', 'env_data.json')
    with open(credentials_file_path, 'r') as f:
        data = json.load(f)
        env_data = data['API'][environment]
        print(f'Environment information for {environment} is: {env_data}')
    return env_data
