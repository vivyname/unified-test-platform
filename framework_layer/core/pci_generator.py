import random

class PCIGenerator:
    @staticmethod
    def generate_pci(length=16):
        """生成指定长度的PCI相关标识（示例为随机数字字符串）"""
        return ''.join([str(random.randint(0, 9)) for _ in range(length)])

    @staticmethod
    def generate_valid_pci():
        """生成符合特定规则的有效PCI（这里仅为示例，实际规则需根据业务）"""
        # 假设有效PCI以'123'开头，后接13位数字
        return '123' + ''.join([str(random.randint(0, 9)) for _ in range(13)])
