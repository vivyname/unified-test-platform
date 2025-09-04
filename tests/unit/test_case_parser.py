import unittest
# 导入待测试的 CaseParser 类
from user_layer.case_parser import CaseParser

class TestCaseParser(unittest.TestCase):
    def setUp(self):
        # 每个测试用例前初始化 CaseParser 实例
        self.parser = CaseParser()

    def test_parse_empty(self):
        # 测试空字符串解析，结果应为空字典
        self.assertEqual(self.parser.parse(''), {})

    def test_parse_valid(self):
        # 测试标准格式字符串解析
        case_str = 'key1:value1;key2:value2'
        expected = {'key1': 'value1', 'key2': 'value2'}
        self.assertEqual(self.parser.parse(case_str), expected)

    def test_parse_invalid(self):
        # 测试部分无效格式字符串，只有有效部分被解析
        case_str = 'key1value1;key2:value2'
        expected = {'key2': 'value2'}
        self.assertEqual(self.parser.parse(case_str), expected)

if __name__ == '__main__':
    # 运行所有测试用例
    unittest.main()
