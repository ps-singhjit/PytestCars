from utils.get_data import get_credentials_data, get_api_credentials_data
import os


def load_env_data():
    environment: str = os.environ["TEST_ENV"]
    if environment == "":
        raise ValueError("TEST_ENV environment variable not set.")
    env_data = get_credentials_data(environment.upper())
    print(env_data)
    return env_data


def load_api_env_data():
    environment: str = os.environ["API_TEST_ENV"]
    if environment == "":
        raise ValueError("API_TEST_ENV environment variable not set.")
    env_data = get_api_credentials_data(environment.upper())
    print(env_data)
    return env_data
