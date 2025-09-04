 
class UploadHandler:
	def __init__(self):
		self.files = []

	def upload(self, file_path: str) -> bool:
		"""模拟文件上传"""
		if file_path:
			self.files.append(file_path)
			return True
		return False

	def list_files(self) -> list:
		"""返回已上传文件列表"""
		return self.files

