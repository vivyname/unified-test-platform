 
class DefectDensity:
	def __init__(self):
		self.defect_data = {}

	def add_defect(self, module, defect_count, loc):
		"""
		添加模块缺陷数据
		:param module: 模块名
		:param defect_count: 缺陷数量
		:param loc: 代码行数
		"""
		self.defect_data[module] = {'defects': defect_count, 'loc': loc}

	def get_density(self, module):
		"""
		获取指定模块的缺陷密度（每千行代码缺陷数）
		"""
		data = self.defect_data.get(module)
		if not data or data['loc'] == 0:
			return 0.0
		return data['defects'] / data['loc'] * 1000

