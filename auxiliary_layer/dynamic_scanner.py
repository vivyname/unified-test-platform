 
class DynamicScanner:
	def __init__(self):
		self.results = []

	def scan(self, target):
		"""
		扫描目标系统，返回模拟结果
		:param target: 扫描目标
		"""
		result = f"Scanned {target}: OK"
		self.results.append(result)
		return result

	def get_results(self):
		return self.results

