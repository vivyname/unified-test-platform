 
class FindBugsIntegration:
	def __init__(self):
		self.issues = []

	def analyze(self, file):
		"""
		分析文件，模拟返回缺陷列表
		:param file: 文件名
		"""
		issue = f"Issue found in {file}"
		self.issues.append(issue)
		return [issue]

	def get_issues(self):
		return self.issues

