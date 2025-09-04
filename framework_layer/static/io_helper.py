import os
import shutil
import json
from datetime import datetime

class IOHelper:
    """文件IO操作辅助类，提供文件读写、目录管理等功能"""
    
    @staticmethod
    def read_file(file_path, encoding='utf-8'):
        """读取文件内容"""
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"文件不存在: {file_path}")
        
        with open(file_path, 'r', encoding=encoding) as f:
            return f.read()
    
    @staticmethod
    def write_file(file_path, content, encoding='utf-8', overwrite=True):
        """写入内容到文件"""
        # 检查目录是否存在，不存在则创建
        dir_path = os.path.dirname(file_path)
        if dir_path and not os.path.exists(dir_path):
            os.makedirs(dir_path, exist_ok=True)
        
        # 检查文件是否存在且不允许覆盖
        if os.path.exists(file_path) and not overwrite:
            raise FileExistsError(f"文件已存在: {file_path}")
        
        with open(file_path, 'w', encoding=encoding) as f:
            f.write(content)
    
    @staticmethod
    def read_json(file_path):
        """读取JSON文件"""
        content = IOHelper.read_file(file_path)
        return json.loads(content)
    
    @staticmethod
    def write_json(file_path, data, indent=2, overwrite=True):
        """写入JSON数据到文件"""
        content = json.dumps(data, ensure_ascii=False, indent=indent)
        IOHelper.write_file(file_path, content, overwrite=overwrite)
    
    @staticmethod
    def copy_file(src_path, dest_path, overwrite=True):
        """复制文件"""
        if not os.path.exists(src_path):
            raise FileNotFoundError(f"源文件不存在: {src_path}")
        
        if os.path.exists(dest_path) and not overwrite:
            raise FileExistsError(f"目标文件已存在: {dest_path}")
        
        # 确保目标目录存在
        dest_dir = os.path.dirname(dest_path)
        if dest_dir and not os.path.exists(dest_dir):
            os.makedirs(dest_dir, exist_ok=True)
        
        shutil.copy2(src_path, dest_path)
    
    @staticmethod
    def create_timestamp_dir(base_dir):
        """创建带时间戳的目录"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        dir_path = os.path.join(base_dir, timestamp)
        os.makedirs(dir_path, exist_ok=True)
        return dir_path
    
