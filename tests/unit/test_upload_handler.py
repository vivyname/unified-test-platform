import unittest
# 导入待测试的 UploadHandler 类
from user_layer.upload_handler import UploadHandler

class TestUploadHandler(unittest.TestCase):
    def setUp(self):
        # 每个测试用例前初始化 UploadHandler 实例
        self.handler = UploadHandler()

    def test_upload(self):
        # 测试上传有效文件路径，返回 True
        self.assertTrue(self.handler.upload('file1.txt'))
        self.assertTrue(self.handler.upload('file2.txt'))
        # 测试上传空路径，返回 False
        self.assertFalse(self.handler.upload(''))

    def test_list_files(self):
        # 上传两个文件后，检查文件列表是否正确
        self.handler.upload('file1.txt')
        self.handler.upload('file2.txt')
        self.assertEqual(self.handler.list_files(), ['file1.txt', 'file2.txt'])

if __name__ == '__main__':
    # 运行所有测试用例
    unittest.main()
