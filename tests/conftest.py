import os

import pytest
from dotenv import load_dotenv

load_dotenv()


@pytest.fixture(scope="session")
def configs():
    return {
        "otp": os.getenv("OTP"),
        "email": os.getenv("EMAIL"),
        "base_url": os.getenv("BASE_URL"),
        "login_me_url": os.getenv("LOGIN_ME_URL"),
        "login_events_url": os.getenv("LOGIN_EVENTS_URL"),
    }
