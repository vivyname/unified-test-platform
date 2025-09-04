
import time

# HeartbeatMonitor 用于定时输出心跳信号，监控系统存活状态
class HeartbeatMonitor:
	def __init__(self, interval=5):
		"""
		:param interval: 心跳间隔（秒）
		"""
		self.interval = interval
		self.active = False

	def start(self):
		"""
		启动心跳监控，定时输出 'Heartbeat: alive'，直到 stop 被调用
		"""
		self.active = True
		while self.active:
			print("Heartbeat: alive")
			time.sleep(self.interval)

	def stop(self):
		"""
		停止心跳监控
		"""
		self.active = False

