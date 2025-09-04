 
class CodeCoverage:
	def __init__(self):
		self.coverage_data = {}

	def add_coverage(self, file, covered, total):
		"""
		添加文件的覆盖率数据
		:param file: 文件名
		:param covered: 覆盖行数
		:param total: 总行数
		"""
		self.coverage_data[file] = {'covered': covered, 'total': total}

	def get_coverage(self, file):
		"""
		获取指定文件的覆盖率百分比
		"""
		data = self.coverage_data.get(file)
		if not data or data['total'] == 0:
			return 0.0
		return data['covered'] / data['total'] * 100

