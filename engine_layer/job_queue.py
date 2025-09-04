
# JobQueue 用于管理任务队列，实现入队、出队等操作
class JobQueue:
	def __init__(self):
		"""
		初始化任务队列
		"""
		self.queue = []

	def enqueue(self, job):
		"""
		将任务加入队列
		:param job: 任务对象或名称
		"""
		self.queue.append(job)

	def dequeue(self):
		"""
		从队列取出最早加入的任务
		:return: 任务对象或名称，队列为空时返回 None
		"""
		if self.queue:
			return self.queue.pop(0)
		return None

	def size(self):
		"""
		返回队列中任务数量
		"""
		return len(self.queue)

