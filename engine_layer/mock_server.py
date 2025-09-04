
# MockServer 用于模拟接口服务，支持自定义路由和响应
class MockServer:
	def __init__(self):
		"""
		初始化路由字典
		"""
		self.routes = {}

	def add_route(self, path, response):
		"""
		添加路由及其响应内容
		:param path: 路径字符串
		:param response: 响应内容
		"""
		self.routes[path] = response

	def get_response(self, path):
		"""
		获取指定路径的响应内容
		:param path: 路径字符串
		:return: 响应内容或 None
		"""
		return self.routes.get(path, None)

