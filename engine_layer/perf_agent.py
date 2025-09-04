
# PerfAgent 用于记录和获取性能指标数据
class PerfAgent:
	def __init__(self):
		"""
		初始化性能指标字典
		"""
		self.metrics = {}

	def record(self, key, value):
		"""
		记录一个性能指标
		:param key: 指标名称
		:param value: 指标值
		"""
		self.metrics[key] = value

	def get_metric(self, key):
		"""
		获取指定名称的性能指标
		:param key: 指标名称
		:return: 指标值或 None
		"""
		return self.metrics.get(key, None)

