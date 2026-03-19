import os
import pytest
from dotenv import load_dotenv
from pathlib import Path

env_path = Path(__file__).resolve().parent / ".env"
load_dotenv(dotenv_path=env_path)


@pytest.fixture
def base_url():
    return "https://cloud-api.yandex.net/v1/disk"


@pytest.fixture
def headers():
    token = os.getenv("YANDEX_TOKEN")

    if not token:
        raise ValueError("YANDEX_TOKEN not found in .env")

    return {
        "Authorization": f"OAuth {token}"
    }


@pytest.fixture
def test_folder():
    return "autotest_folder"