
import os
import shutil

def read_file(file_path, mode='r'):
    """读取文件内容，默认以文本模式读取"""
    try:
        with open(file_path, mode, encoding='utf-8') as file:
            return file.read()
    except FileNotFoundError:
        print(f"文件 {file_path} 不存在")
        return None
    except Exception as e:
        print(f"读取文件 {file_path} 时发生错误：{e}")
        return None

def write_file(file_path, content, mode='w'):
    """写入内容到文件，默认以写入模式（覆盖原有内容）"""
    try:
        with open(file_path, mode, encoding='utf-8') as file:
            file.write(content)
        return True
    except Exception as e:
        print(f"写入文件 {file_path} 时发生错误：{e}")
        return False

def get_file_extension(file_path):
    """获取文件的扩展名"""
    _, ext = os.path.splitext(file_path)
    return ext.lstrip('.').lower()

def copy_file(src, dst):
    """复制文件到目标路径"""
    try:
        shutil.copy2(src, dst)
        return True
    except Exception as e:
        print(f"复制文件失败: {e}")
        return False

def delete_file(file_path):
    """删除指定文件"""
    try:
        os.remove(file_path)
        return True
    except Exception as e:
        print(f"删除文件失败: {e}")
        return False

def get_file_size(file_path):
    """获取文件大小（字节）"""
    try:
        return os.path.getsize(file_path)
    except Exception as e:
        print(f"获取文件大小失败: {e}")
        return -1
