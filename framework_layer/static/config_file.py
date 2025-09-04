import configparser
import os

class ConfigFile:
    """配置文件处理类,用于读取INI格式的配置文件"""
    
    def __init__(self, config_path):
        """初始化配置文件解析器并加载配置文件"""
        self.config = configparser.ConfigParser()
        self.config_path = config_path
        self._load_config()
    
    def _load_config(self):
        """加载配置文件，若文件不存在则创建空配置"""
        if os.path.exists(self.config_path):
            self.config.read(self.config_path, encoding='utf-8')
        else:
            # 若配置文件不存在，创建空文件
            with open(self.config_path, 'w', encoding='utf-8') as f:
                self.config.write(f)
    
    def get_value(self, section, key, fallback=None):
        """获取指定section和key的配置值"""
        try:
            return self.config.get(section, key)
        except (configparser.NoSectionError, configparser.NoOptionError):
            return fallback
    
    def set_value(self, section, key, value):
        """设置配置值并保存到文件"""
        if not self.config.has_section(section):
            self.config.add_section(section)
        self.config.set(section, key, value)
        
        with open(self.config_path, 'w', encoding='utf-8') as f:
            self.config.write(f)
    
    def get_section(self, section):
        """获取整个section的配置项"""
        if self.config.has_section(section):
            return dict(self.config.items(section))
        return {}
