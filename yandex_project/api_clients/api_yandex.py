from yandex_project.api_clients.api_client import APIClient
from yandex_project.configurations.configuration import Configuration
from yandex_project.enums.endpoint import Endpoint
from yandex_project.enums.parameter_request import ParameterRequest
from urllib.parse import urljoin


class APIYandex(APIClient):

    @classmethod
    def _get_url(cls):
        return super().base_url()

    @classmethod
    def _get_headers(cls):
        return Configuration.headers()

    @classmethod
    def get_upload_file(cls, name_file, overwrite=None):
        params = {ParameterRequest.PATH.value: name_file}
        if overwrite:
            params[ParameterRequest.OVERWRITE.value] = overwrite
        return super().get(urljoin(cls._get_url(), Endpoint.RESOURCES.value + Endpoint.UPLOAD.value),
                           cls._get_headers(),
                           params)

    @classmethod
    def put_upload_file(cls, url, file_path):
        with open(file_path, "rb") as file:
            data_file = file.read()
        return super().put(url, data=data_file)

    @classmethod
    def post_move(cls, name_file, name_copy_file):
        params = {
            ParameterRequest.FROM.value: name_file,
            ParameterRequest.PATH.value: name_copy_file
        }
        return super().post(urljoin(cls._get_url(), Endpoint.RESOURCES.value + Endpoint.MOVE.value), cls._get_headers(),
                            params)

    @classmethod
    def get_trash_file(cls):
        return super().get(urljoin(cls._get_url(), Endpoint.TRASH.value + Endpoint.RESOURCES.value), cls._get_headers())

    @classmethod
    def put_restore_file(cls, file_path):
        params = {ParameterRequest.PATH.value: file_path}
        return super().put(
            urljoin(cls._get_url(), Endpoint.TRASH.value + Endpoint.RESOURCES.value + Endpoint.RESTORE.value),
            headers=cls._get_headers(), params=params)

    @classmethod
    def delete_file(cls, name_file, permanently=None):
        params = {ParameterRequest.PATH.value: name_file}
        if permanently:
            params[ParameterRequest.PERMANENTLY.value] = permanently
        return super().delete(urljoin(cls._get_url(), Endpoint.RESOURCES.value), headers=cls._get_headers(),
                              params=params)
