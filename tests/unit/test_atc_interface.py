import unittest
# 导入待测试的 ATCInterface 类
from user_layer.atc_interface import ATCInterface

class TestATCInterface(unittest.TestCase):
    def setUp(self):
        # 每个测试用例前初始化 ATCInterface 实例
        self.atc = ATCInterface()

    def test_init(self):
        # 测试初始化状态是否为 'initialized'
        self.assertEqual(self.atc.status, 'initialized')

    def test_connect(self):
        # 测试连接成功时返回 True，状态变为 'connected'
        self.assertTrue(self.atc.connect('target_system'))
        self.assertEqual(self.atc.status, 'connected')
        # 测试连接失败（目标为空）时返回 False
        self.assertFalse(self.atc.connect(''))

    def test_disconnect(self):
        # 先连接，再断开，断开成功返回 True，状态变为 'disconnected'
        self.atc.connect('target_system')
        self.assertTrue(self.atc.disconnect())
        self.assertEqual(self.atc.status, 'disconnected')
        # 再次断开（已断开状态）应返回 False
        self.assertFalse(self.atc.disconnect())

if __name__ == '__main__':
    # 运行所有测试用例
    unittest.main()
