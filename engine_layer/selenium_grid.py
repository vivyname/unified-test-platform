
# SeleniumGrid 用于管理 Selenium Grid 节点，实现添加、移除和列出节点
class SeleniumGrid:
	def __init__(self):
		"""
		初始化节点列表
		"""
		self.nodes = []

	def add_node(self, node):
		"""
		添加一个节点到 Grid
		:param node: 节点对象或名称
		"""
		self.nodes.append(node)

	def remove_node(self, node):
		"""
		从 Grid 移除指定节点
		:param node: 节点对象或名称
		"""
		if node in self.nodes:
			self.nodes.remove(node)

	def list_nodes(self):
		"""
		返回当前 Grid 中所有节点列表
		"""
		return self.nodes

