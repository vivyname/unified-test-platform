
# DockerConfig 用于管理 Docker 容器的启动参数
class DockerConfig:
	def __init__(self, image, ports=None, env=None):
		"""
		:param image: 镜像名称
		:param ports: 端口映射，格式为 {主机端口:容器端口}
		:param env: 环境变量，格式为 {变量名:值}
		"""
		self.image = image
		self.ports = ports or {}
		self.env = env or {}

	def get_run_command(self):
		"""
		生成 docker run 命令字符串
		:return: 完整的 docker run 命令
		"""
		cmd = f"docker run -d"
		# 添加端口映射参数
		for host_port, container_port in self.ports.items():
			cmd += f" -p {host_port}:{container_port}"
		# 添加环境变量参数
		for k, v in self.env.items():
			cmd += f" -e {k}={v}"
		# 添加镜像名
		cmd += f" {self.image}"
		return cmd

