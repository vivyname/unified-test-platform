
# unified-test-platform 主入口
import argparse
import sys
from framework_layer.core.log import get_logger

def main():
	parser = argparse.ArgumentParser(description='统一自动化测试平台')
	parser.add_argument('--run', choices=['unit', 'functional', 'performance', 'security'], help='运行指定类型测试')
	args = parser.parse_args()

	logger = get_logger('main')
	logger.info('测试平台启动')

	if args.run == 'unit':
		logger.info('运行单元测试...')
		import subprocess
		subprocess.run([sys.executable, '-m', 'unittest', 'discover', 'tests/unit'])
	elif args.run == 'functional':
		logger.info('运行功能测试...')
		import subprocess
		subprocess.run([sys.executable, '-m', 'pytest', 'tests/functional'])
	elif args.run == 'performance':
		logger.info('运行性能测试...')
		import subprocess
		subprocess.run([sys.executable, '-m', 'unittest', 'discover', 'tests/performance'])
	elif args.run == 'security':
		logger.info('运行安全测试...')
		import subprocess
		subprocess.run([sys.executable, 'tests/security/security_scan.py'])
	else:
		logger.info('请指定 --run 参数，如 unit、functional、performance、security')

if __name__ == '__main__':
	main()
