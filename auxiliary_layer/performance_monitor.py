 
class PerformanceMonitor:
	def __init__(self):
		self.metrics = {}

	def record_metric(self, name, value):
		"""
		记录性能指标
		:param name: 指标名称
		:param value: 指标值
		"""
		self.metrics[name] = value

	def get_metric(self, name):
		return self.metrics.get(name, None)

