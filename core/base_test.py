import allure
import pytest
from core.client import APIClient
from utils.logger import logger

class BaseAPITest:

    @pytest.fixture(autouse=True)
    def setup_client(self, token):
        """
        自动为每个测试方法注入带 token 的 APIClient
        """
        logger.info("========== 测试开始 ==========")
        self.client = APIClient(token=token)
        yield
        logger.info("========== 测试结束 ==========")
        self.client.close()

    def attach(self, title, data):
        allure.attach(
            str(data),
            name=title,
            attachment_type=allure.attachment_type.TEXT
        )
