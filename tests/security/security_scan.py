 
import unittest
import os
import re
import subprocess
import pkg_resources
from pip._internal.cli.main import main as pip_main

class SecurityScanner:
    def __init__(self, project_path):
        self.project_path = project_path

    def check_dependency_vulnerabilities(self):
        """检查项目依赖库的漏洞"""
        print("开始检查依赖库漏洞...")
        # 生成依赖清单
        try:
            with open("requirements.txt", "w") as f:
                pip_main(["freeze"], stdout=f)
            # 使用安全工具检查依赖漏洞（这里以 safety 为例，需提前安装：pip install safety）
            result = subprocess.run(
                ["safety", "check", "-r", "requirements.txt"],
                capture_output=True,
                text=True
            )
            print(result.stdout)
            if result.returncode != 0:
                print("发现依赖库漏洞！")
            return result.returncode == 0
        except Exception as e:
            print(f"依赖库漏洞检查出错：{e}")
            return False

    def scan_sensitive_info(self):
        """扫描代码中的敏感信息（如密码、密钥等）"""
        print("开始扫描敏感信息...")
        sensitive_patterns = [
            r"password\s*=\s*['\"][^'\"]+['\"]",
            r"secret\s*=\s*['\"][^'\"]+['\"]",
            r"api[_-]?key\s*=\s*['\"][^'\"]+['\"]",
            r"token\s*=\s*['\"][^'\"]+['\"]"
        ]
        sensitive_files = []
        for root, _, files in os.walk(self.project_path):
            for file in files:
                if file.endswith((".py", ".json", ".yml", ".yaml")):
                    file_path = os.path.join(root, file)
                    try:
                        with open(file_path, "r", encoding="utf-8") as f:
                            content = f.read()
                            for pattern in sensitive_patterns:
                                if re.search(pattern, content, re.IGNORECASE):
                                    sensitive_files.append(file_path)
                                    break
                    except Exception as e:
                        print(f"读取文件 {file_path} 出错：{e}")
        if sensitive_files:
            print("发现包含敏感信息的文件：")
            for file in sensitive_files:
                print(f"- {file}")
            return False
        else:
            print("未发现敏感信息")
            return True

    def run_all_scans(self):
        """运行所有安全扫描"""
        dep_result = self.check_dependency_vulnerabilities()
        info_result = self.scan_sensitive_info()
        return dep_result and info_result

if __name__ == "__main__":
    scanner = SecurityScanner(os.getcwd())
    is_secure = scanner.run_all_scans()
    if is_secure:
        print("安全扫描通过，未发现严重安全问题。")
    else:
        print("安全扫描未通过，存在安全风险！")

if __name__ == '__main__':
	unittest.main()

