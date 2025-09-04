import configparser
import os

class ConfigFile:
    def __init__(self, config_path):
        self.config = configparser.ConfigParser()
        if os.path.exists(config_path):
            self.config.read(config_path, encoding='utf-8')
        else:
            raise FileNotFoundError(f"配置文件 {config_path} 不存在")

    def get_value(self, section, key):
        """获取配置文件中指定section和key的值"""
        try:
            return self.config.get(section, key)
        except (configparser.NoSectionError, configparser.NoOptionError):
            return None