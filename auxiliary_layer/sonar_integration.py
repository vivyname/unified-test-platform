 
class SonarIntegration:
	def __init__(self):
		self.analysis_results = {}

	def analyze(self, project):
		"""
		分析项目，模拟返回分析结果
		:param project: 项目名称
		"""
		result = f"Analysis for {project}: OK"
		self.analysis_results[project] = result
		return result

	def get_result(self, project):
		return self.analysis_results.get(project, None)

