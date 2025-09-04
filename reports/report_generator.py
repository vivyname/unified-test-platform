 
class ReportGenerator:
	def __init__(self):
		self.sections = []

	def add_section(self, title, content):
		"""
		添加报告章节
		:param title: 章节标题
		:param content: 章节内容
		"""
		self.sections.append({'title': title, 'content': content})

	def generate(self):
		"""
		生成完整报告文本
		"""
		report = ''
		for section in self.sections:
			report += f"# {section['title']}\n{section['content']}\n\n"
		return report

