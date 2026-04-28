import pytest
from config.settings import settings
import requests


@pytest.fixture(scope="session")
def token():
    """
    会话级别：只获取一次 Token（鉴权）。
    """
    path = f'{settings["http"]["base_url"]}/auth?apiKey={settings["http"]["apiKey"]}'


    resp = requests.get(url=path).json()

    assert "value" in resp, "鉴权接口未返回 token"

    return resp["value"]


@pytest.fixture(scope="session")
def headers(token):
    """
    注入 Authorization 头部，供所有接口复用。
    """
    base_headers = settings.get("default_headers", {})

    base_headers["Authorization"] = f"Bearer {token}"
    base_headers["Accept"] = "application/json"
    base_headers["Content-Type"] = "application/json"

    return base_headers


