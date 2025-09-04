import os

class IOHelper:
    @staticmethod
    def read_file(file_path):
        """读取文件内容"""
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"文件 {file_path} 不存在")
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()

    @staticmethod
    def write_file(file_path, content):
        """写入内容到文件"""
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)

    @staticmethod
    def create_dir(dir_path):
        """创建目录（如果不存在）"""
        if not os.path.exists(dir_path):
            os.makedirs(dir_path)