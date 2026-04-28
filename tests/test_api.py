import os
import pytest
import allure
from utils.data_loader import load_excel_cases
from core.base_test import BaseAPITest
from utils.assert_helper import assert_response

# 读取 YAML
FILE_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data/api_cases.xlsx")
cases = load_excel_cases(FILE_PATH)


@pytest.mark.parametrize("case", cases)
class TestAPI(BaseAPITest):

    def test_api(self, case):

        feature = case.get("feature", "未命名模块")
        story = case.get("story", "未命名功能")
        title = case.get("title", "未命名用例")
        method = case.get("method", "GET")
        path = case.get("path")
        request_body = case.get("request")
        expect = case.get("expect")

        with allure.step(f"{feature} / {story} / {title}"):
            allure.dynamic.feature(feature)
            allure.dynamic.story(story)
            allure.dynamic.title(title)

            # 发起请求（注意这里使用 request_data）
            resp = self.client.request(method, path, request_data=request_body).json()

            # Allure attach
            self.attach("请求 URL", path)
            self.attach("请求参数", request_body)
            self.attach("响应内容", resp)

            # 通用断言
            assert_response(resp, expect)
