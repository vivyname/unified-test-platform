
# TestNGListener 用于监听测试用例的开始和结束事件
class TestNGListener:
	def __init__(self):
		"""
		初始化事件列表
		"""
		self.events = []

	def on_test_start(self, test_name):
		"""
		记录测试开始事件
		:param test_name: 测试用例名称
		"""
		self.events.append(f"start:{test_name}")

	def on_test_end(self, test_name):
		"""
		记录测试结束事件
		:param test_name: 测试用例名称
		"""
		self.events.append(f"end:{test_name}")

	def get_events(self):
		"""
		获取所有已记录的事件
		:return: 事件列表
		"""
		return self.events

