def get_by_path(data, path: str):
    parts = path.split(".")
    for p in parts:
        if p not in data:
            return None
        data = data[p]
    return data

def assert_response(resp, expect):
    # 基础断言
    if "state" in expect:
        assert resp["state"] == expect["state"]

    if "message" in expect:
        assert resp["message"] == expect["message"]

    # 字段存在性检查
    if "has_fields" in expect:
        for field in expect["has_fields"]:
            value = get_by_path(resp, field)
            assert value is not None, f"Field '{field}' not found in response"
