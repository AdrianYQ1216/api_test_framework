import requests
from config.settings import settings
from utils.logger import logger


class APIClient:
    def __init__(self, token):
        self.session = requests.Session()
        self.base_url = settings["http"]["base_url"]
        self.headers = settings["default_headers"].copy()
        self._init_token(token)

    def _init_token(self, token):
        self.headers["Authorization"] = f"Bearer {token}"
        logger.info(f"[AUTH SUCCESS] token={token}")

    def request(self, method: str, path: str, request_data: dict = None):
        url = f"{self.base_url}/{path}"
        method = method.upper()
        request_data = request_data or {}

        # --- 自动区分 GET / POST 参数 ---
        params = request_data if method == "GET" else None
        json_data = request_data if method != "GET" else None

        logger.info(f"[REQUEST] {method} {url} | params={params} json={json_data}")

        resp = self.session.request(
            method=method,
            url=url,
            headers=self.headers,
            params=params,
            json=json_data
        )

        logger.info(f"[RESPONSE] {method} {url} | {resp.text}")
        return resp

    # GET / POST 封装
    def get(self, path: str, request_data: dict = None):
        return self.request("GET", path, request_data)

    def post(self, path: str, request_data: dict = None):
        return self.request("POST", path, request_data)

    def close(self):
        self.session.close()
