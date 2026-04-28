import subprocess
import shutil
import os

ALLURE_DIR = "allure-results"

def run_tests():
    print("正在执行测试用例...")

    # --- 清理上一次的 Allure 报告 ---
    if os.path.exists(ALLURE_DIR):
        shutil.rmtree(ALLURE_DIR)
        print(f"已清理旧的 Allure 报告目录：{ALLURE_DIR}")

    # 运行 pytest
    result = subprocess.run(
        ["pytest", "tests", f"--alluredir={ALLURE_DIR}"],
        text=True
    )

    if result.returncode == 0:
        print("测试全部通过")
    else:
        print("测试失败，但继续生成 Allure 报告...")

    # 启动 Allure 报告
    print("启动 Allure 报告...")
    try:
        subprocess.run(["allure", "serve", ALLURE_DIR])
    except FileNotFoundError:
        print("ERROR：系统找不到 `allure` 命令")
        print("请先安装 Allure CLI：")
        print("   brew install allure")

if __name__ == "__main__":
    run_tests()
