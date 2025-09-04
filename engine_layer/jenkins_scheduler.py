
# JenkinsScheduler 用于管理 Jenkins 任务调度
class JenkinsScheduler:
	def __init__(self):
		"""
		初始化任务列表
		"""
		self.jobs = []

	def add_job(self, job_name):
		"""
		添加一个 Jenkins 任务
		:param job_name: 任务名称
		"""
		self.jobs.append(job_name)

	def list_jobs(self):
		"""
		返回所有已添加的 Jenkins 任务名称列表
		"""
		return self.jobs

