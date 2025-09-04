import requests

class HTTPHelper:
    @staticmethod
    def get(url, params=None, headers=None):
        """发送GET请求"""
        response = requests.get(url, params=params, headers=headers)
        return response

    @staticmethod
    def post(url, data=None, json=None, headers=None):
        """发送POST请求"""
        response = requests.post(url, data=data, json=json, headers=headers)
        return response

    @staticmethod
    def put(url, data=None, headers=None):
        """发送PUT请求"""
        response = requests.put(url, data=data, headers=headers)
        return response

    @staticmethod
    def delete(url, headers=None):
        """发送DELETE请求"""
        response = requests.delete(url, headers=headers)
        return response