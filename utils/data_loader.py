import json
import os

import yaml
import pandas as pd
from urllib.parse import parse_qsl, urlencode

def load_yaml_cases(path: str) -> list[dict]:
    with open(path, "r", encoding="utf-8") as f:
        data = yaml.safe_load(f)

    cases = []

    for case in data:
        # GET 参数在 params 字段
        if case.get("method", "").upper() == "GET" and "params" in case:
            # 转成 dict 方便 APIClient 处理
            param_str = case.pop("params")
            param_dict = {}
            for kv in param_str.split("&"):
                if "=" in kv:
                    k, v = kv.split("=", 1)
                    param_dict[k] = v
            case["request"] = param_dict  # 统一放在 request 字段

        if "request" not in case or case["request"] is None:
            case["request"] = {}

        cases.append(case)

    return cases



def _safe_json_load(value: str) -> dict:
    if not value or not isinstance(value, str):
        return {}

    value = value.strip()
    if value == "":
        return {}

    try:
        return json.loads(value)
    except Exception as e:
        raise ValueError(f"JSON 解析失败：{value}") from e


def load_excel_cases(file_path: str, sheet_name: str = "Sheet1") -> list:
    df = pd.read_excel(file_path, sheet_name=sheet_name, dtype=str)
    df.fillna("", inplace=True)

    cases = df.to_dict(orient="records")

    processed = []
    for case in cases:
        method = case.get("method", "").upper()

        # GET → only expect
        if method == "GET":
            case["expect"] = _safe_json_load(case.get("expect", ""))

        # POST → request + expect
        elif method == "POST":
            case["request"] = _safe_json_load(case.get("request", ""))
            case["expect"] = _safe_json_load(case.get("expect", ""))

        # 其他 method 不做特殊处理，也可以按需扩展
        processed.append(case)

    return processed


def replace_request_fields(request, replace_map: dict):
    if not request:
        return request

    replace_map_lower = {k.lower(): v for k, v in replace_map.items()}

    if isinstance(request, dict):
        for k in request:
            if k.lower() in replace_map_lower:
                request[k] = replace_map_lower[k.lower()]
        return request

    if isinstance(request, str):
        params = parse_qsl(request, keep_blank_values=True)
        new_params = []

        for k, v in params:
            if k.lower() in replace_map_lower:
                new_params.append((k, replace_map_lower[k.lower()]))
            else:
                new_params.append((k, v))

        return urlencode(new_params)

    return request

