import pytest
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


@pytest.fixture(scope="session")
def api_client():
    """Shared requests.Session with standard JSON headers."""
    session = requests.Session()
    session.headers.update(
        {
            "Accept": "application/json",
            "Content-Type": "application/json; charset=UTF-8",
            "User-Agent": "pytest-api-security-suite/1.0",
        }
    )
    yield session
    session.close()


@pytest.fixture(scope="session")
def base_url() -> str:
    return BASE_URL
