from rest_api.api_clients.api_client import APIClient


class PostsApi(APIClient):
    ROUTE = "posts/"

    @classmethod
    def _get_url(cls):
        return super().base_url() + cls.ROUTE

    @classmethod
    def get_request_all(cls, params=None):
        return super().get(cls._get_url(), params)

    @classmethod
    def get_request_by_id(cls, message_id, params=None):
        return super().get(cls._get_url() + str(message_id), params)

    @classmethod
    def post_request(cls, data):
        return super().post(cls._get_url(), data)
