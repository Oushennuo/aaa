import os
import subprocess
import sys


def run_tests(test_case=None):
    project_root = os.path.dirname(os.path.abspath(__file__))
    os.chdir(project_root)

    if test_case:
        cmd = [
            sys.executable, "-m", "pytest",
            f"testcases/{test_case}",
            "-v", "--tb=short",
            "--alluredir=reports/allure-results"
        ]
    else:
        cmd = [
            sys.executable, "-m", "pytest",
            "testcases/",
            "-v", "--tb=short",
            "--alluredir=reports/allure-results"
        ]

    print(f"Running command: {' '.join(cmd)}")
    result = subprocess.run(cmd, capture_output=True, text=True)
    print(result.stdout)
    if result.stderr:
        print("STDERR:", result.stderr)
    return result.returncode


def generate_report():
    project_root = os.path.dirname(os.path.abspath(__file__))
    os.chdir(project_root)

    cmd = ["allure", "generate", "reports/allure-results", "-o", "reports/allure-report", "--clean"]
    print(f"Generating report: {' '.join(cmd)}")
    result = subprocess.run(cmd, capture_output=True, text=True)
    print(result.stdout)
    if result.stderr:
        print("STDERR:", result.stderr)
    return result.returncode


def main():
    print("=" * 50)
    print("  微服务商城接口自动化测试框架")
    print("=" * 50)
    print("\n请选择测试模式:")
    print("1. 运行所有测试用例")
    print("2. 仅运行商品服务测试")
    print("3. 仅运行订单服务测试")
    print("4. 仅运行核心业务链路测试")
    print("5. 生成测试报告")
    print("6. 运行测试并生成报告")

    choice = input("\n请输入选择 (1-6): ")

    if choice == "1":
        run_tests()
    elif choice == "2":
        run_tests("test_goods.py")
    elif choice == "3":
        run_tests("test_order.py")
    elif choice == "4":
        run_tests("test_business.py")
    elif choice == "5":
        generate_report()
    elif choice == "6":
        run_tests()
        generate_report()
    else:
        print("无效选择，请重新运行")


if __name__ == "__main__":
    main()