class ATCInterface:
	def __init__(self):
		self.status = 'initialized'

	def connect(self, target: str) -> bool:
		"""模拟连接到目标系统"""
		if target:
			self.status = 'connected'
			return True
		return False

	def disconnect(self) -> bool:
		"""断开连接"""
		if self.status == 'connected':
			self.status = 'disconnected'
			return True
		return False



