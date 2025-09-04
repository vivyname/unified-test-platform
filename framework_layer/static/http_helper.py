import requests
import json
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

class HTTPHelper:
    """HTTP请求辅助类，封装GET/POST等请求方法并支持重试机制"""
    
    def __init__(self, timeout=10, retry_count=3, backoff_factor=0.3):
        """初始化请求会话和重试策略"""
        self.session = requests.Session()
        
        # 配置重试策略
        retry_strategy = Retry(
            total=retry_count,
            backoff_factor=backoff_factor,
            status_forcelist=[429, 500, 502, 503, 504]
        )
        adapter = HTTPAdapter(max_retries=retry_strategy)
        self.session.mount("http://", adapter)
        self.session.mount("https://", adapter)
        
        self.timeout = timeout
    
    def _handle_response(self, response):
        """处理响应结果，解析JSON并检查状态码"""
        try:
            response.raise_for_status()
            return {
                'success': True,
                'status_code': response.status_code,
                'data': response.json() if response.text else None,
                'headers': dict(response.headers)
            }
        except json.JSONDecodeError:
            return {
                'success': True,
                'status_code': response.status_code,
                'data': response.text,
                'headers': dict(response.headers)
            }
        except requests.exceptions.RequestException as e:
            return {
                'success': False,
                'error': str(e),
                'status_code': response.status_code if response else None
            }
    
    def get(self, url, params=None, headers=None):
        """发送GET请求"""
        try:
            response = self.session.get(
                url,
                params=params,
                headers=headers,
                timeout=self.timeout
            )
            return self._handle_response(response)
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    def post(self, url, data=None, json=None, headers=None):
        """发送POST请求"""
        try:
            response = self.session.post(
                url,
                data=data,
                json=json,
                headers=headers,
                timeout=self.timeout
            )
            return self._handle_response(response)
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    def close(self):
        """关闭会话释放资源"""
        self.session.close()
    
