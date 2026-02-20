import requests
from py_selenium_auto_core.logging.logger import Logger
from http import HTTPMethod
from rest_api.configurations.configuration import Configuration


class APIClient:

    @staticmethod
    def base_url():
        return Configuration.api_url()

    @staticmethod
    def _send_request(method, url, **kwargs):
        Logger.info(f"Sending a {method.value} request to URL: {url}")
        if kwargs.get('json'):
            Logger.info(f"Data request: {kwargs.get('json')}")
        response = requests.request(method.value, url, **kwargs)
        return response

    @staticmethod
    def get(url, params=None):
        return APIClient._send_request(HTTPMethod.GET, url, params=params)

    @staticmethod
    def post(url, data):
        return APIClient._send_request(HTTPMethod.POST, url, json=data)
