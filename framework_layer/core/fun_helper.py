import hashlib
import time

class FunHelper:
    @staticmethod
    def md5(text):
        """生成字符串的MD5值"""
        return hashlib.md5(text.encode('utf-8')).hexdigest()

    @staticmethod
    def sleep(seconds):
        """线程休眠指定秒数"""
        time.sleep(seconds)

    @staticmethod
    def is_contain(sub_str, main_str):
        """判断子字符串是否在主字符串中"""
        if sub_str and main_str:
            return sub_str in main_str
        return False