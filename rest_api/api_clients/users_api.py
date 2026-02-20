from rest_api.api_clients.api_client import APIClient


class UsersApi(APIClient):
    ROUTE = "users/"

    @classmethod
    def _get_url(cls):
        return super().base_url() + cls.ROUTE

    @classmethod
    def get_request_all(cls, params=None):
        return super().get(cls._get_url(), params)

    @classmethod
    def get_request_by_id(cls, user_id, params=None):
        return super().get(cls._get_url() + str(user_id), params)
