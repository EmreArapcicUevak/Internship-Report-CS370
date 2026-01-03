from dotenv import load_dotenv
import os

def get_service_test_device(**overrides):
    load_dotenv()

    # Default values from .env
    device = {
        'device_type': os.getenv('DEVICE_TYPE'),
        'host': os.getenv('HOST'),
        'username': os.getenv('USERNAME_LOGIN'),
        'password': os.getenv('PASSWORD'),
        'secret': os.getenv('SECRET'),
        'port': int(os.getenv('PORT', 22)),
        'conn_timeout': int(os.getenv('TIMEOUT', 10)),
    }

    # Override with any passed kwargs
    device.update(overrides)
    return device