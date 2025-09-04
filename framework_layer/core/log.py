import logging
import os
from datetime import datetime

class Log:
    def __init__(self, log_name=None):
        if not log_name:
            log_name = f"log_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"
        log_dir = "logs"
        if not os.path.exists(log_dir):
            os.makedirs(log_dir)
        log_path = os.path.join(log_dir, log_name)

        self.logger = logging.getLogger(log_name)
        self.logger.setLevel(logging.DEBUG)

        # 文件处理器
        file_handler = logging.FileHandler(log_path, encoding='utf-8')
        file_handler.setLevel(logging.DEBUG)

        # 控制台处理器
        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.INFO)

        # 日志格式
        formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        file_handler.setFormatter(formatter)
        console_handler.setFormatter(formatter)

        self.logger.addHandler(file_handler)
        self.logger.addHandler(console_handler)

    def debug(self, message):
        """记录DEBUG级别日志"""
        self.logger.debug(message)

    def info(self, message):
        """记录INFO级别日志"""
        self.logger.info(message)

    def warning(self, message):
        """记录WARNING级别日志"""
        self.logger.warning(message)

    def error(self, message):
        """记录ERROR级别日志"""
        self.logger.error(message)

    def critical(self, message):
        """记录CRITICAL级别日志"""
        self.logger.critical(message)