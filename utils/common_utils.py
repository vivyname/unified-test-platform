def is_empty(value):
    """判断值是否为空（None、空字符串、空列表等）"""
    if value is None:
        return True
    if isinstance(value, (str, list, dict, tuple)):
        return len(value) == 0
    return False

def convert_to_int(value, default=0):
    """将值转换为整数，转换失败返回默认值"""
    try:
        return int(value)
    except (ValueError, TypeError):
        return default

def merge_dicts(dict1, dict2):
    """合并两个字典，dict2 中的键值对会覆盖 dict1 中的"""
    merged_dict = dict1.copy()
    merged_dict.update(dict2)
    return merged_dict
# 通用工具函数模块
import os
import json
import datetime

def read_json(path):
    """读取 JSON 文件并返回数据"""
    with open(path, 'r', encoding='utf-8') as f:
        return json.load(f)

def write_json(path, data):
    """将数据写入 JSON 文件"""
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def get_timestamp():
    """获取当前时间戳字符串"""
    return datetime.datetime.now().strftime('%Y%m%d%H%M%S')

def ensure_dir(path):
    """确保目录存在，不存在则创建"""
    if not os.path.exists(path):
        os.makedirs(path)
