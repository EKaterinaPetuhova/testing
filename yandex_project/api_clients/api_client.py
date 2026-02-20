import requests
from py_selenium_auto_core.logging.logger import Logger
from http import HTTPMethod
from yandex_project.configurations.configuration import Configuration


class APIClient:
    PARAMETER_JSON = "json"

    @staticmethod
    def base_url():
        return Configuration.api_url()

    @classmethod
    def _send_request(cls, method, url, **kwargs):
        Logger.info(f"Sending a {method.value} request to URL: {url}")
        if kwargs.get(cls.PARAMETER_JSON):
            Logger.info(f"Data request: {kwargs.get(cls.PARAMETER_JSON)}")
        response = requests.request(method.value, url, **kwargs)
        return response

    @staticmethod
    def get(url, headers=None, params=None):
        return APIClient._send_request(HTTPMethod.GET, url, headers=headers, params=params)

    @staticmethod
    def post(url, headers=None, params=None):
        return APIClient._send_request(HTTPMethod.POST, url, headers=headers, params=params)

    @staticmethod
    def put(url, headers=None, params=None, data=None):
        return APIClient._send_request(HTTPMethod.PUT, url, headers=headers, params=params, data=data)

    @staticmethod
    def delete(url, headers=None, params=None):
        return APIClient._send_request(HTTPMethod.DELETE, url, headers=headers, params=params)
