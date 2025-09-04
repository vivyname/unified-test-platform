
# MachinePool 用于管理测试机器池，实现添加、移除和列出机器
class MachinePool:
	def __init__(self):
		"""
		初始化机器池列表
		"""
		self.machines = []

	def add_machine(self, machine):
		"""
		添加一台机器到池中
		:param machine: 机器对象或名称
		"""
		self.machines.append(machine)

	def remove_machine(self, machine):
		"""
		从池中移除指定机器
		:param machine: 机器对象或名称
		"""
		if machine in self.machines:
			self.machines.remove(machine)

	def list_machines(self):
		"""
		返回当前池中所有机器列表
		"""
		return self.machines

