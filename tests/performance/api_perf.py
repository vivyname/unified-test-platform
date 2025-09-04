
import unittest
import time
import threading

class TestApiPerformance(unittest.TestCase):
	def test_response_time(self):
		"""测试单次 API 响应时间"""
		start = time.time()
		time.sleep(0.5)  # 模拟 API 调用
		end = time.time()
		self.assertLess(end - start, 1)

	def test_throughput(self):
		"""测试 API 吞吐量（单位时间内请求数）"""
		request_count = 20
		start = time.time()
		for _ in range(request_count):
			time.sleep(0.05)  # 模拟每次 API 调用
		end = time.time()
		throughput = request_count / (end - start)
		print(f"吞吐量: {throughput:.2f} req/s")
		self.assertGreater(throughput, 10)

	def test_concurrent_requests(self):
		"""测试 API 并发处理能力"""
		def mock_api():
			time.sleep(0.2)
		threads = []
		start = time.time()
		for _ in range(10):
			t = threading.Thread(target=mock_api)
			threads.append(t)
			t.start()
		for t in threads:
			t.join()
		end = time.time()
		print(f"10 并发请求总耗时: {end - start:.2f}s")
		self.assertLess(end - start, 2)

if __name__ == '__main__':
	unittest.main()

