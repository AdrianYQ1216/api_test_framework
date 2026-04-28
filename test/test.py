import hmac
import hashlib
import base64

# 建议你在配置里放一个固定的 SECRET_KEY，用于保证不可预测性
SECRET_KEY = b"your-secret-key-please-change"

def generate_token(username: str) -> str:
    """
    根据用户名生成唯一、可复现、不可逆的 token。
    """
    if not username:
        raise ValueError("username cannot be empty")

    # 计算 HMAC-SHA256
    digest = hmac.new(SECRET_KEY, username.encode(), hashlib.sha256).digest()

    # 使用 URL-safe base64 编码（长度约 43 字节）
    token = base64.urlsafe_b64encode(digest).decode().rstrip("=")

    return token


if __name__ == "__main__":
    token = generate_token("VUSER01")
    print(token)