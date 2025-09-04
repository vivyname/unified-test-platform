 
class CaseParser:
	def __init__(self):
		pass

	def parse(self, case_str: str) -> dict:
		"""解析用例字符串为字典"""
		if not case_str:
			return {}
		# 假设用例格式为 key1:value1;key2:value2
		result = {}
		for item in case_str.split(';'):
			if ':' in item:
				k, v = item.split(':', 1)
				result[k.strip()] = v.strip()
		return result

