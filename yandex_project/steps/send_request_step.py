from yandex_project.api_clients.api_yandex import APIYandex
from yandex_project.utility.api_utilities import APIUtilities
from yandex_project.models.response_model import ResponseModel


class SendRequestStep:

    @staticmethod
    def upload_file(file_name, file_path, overwrite=None):
        response = APIYandex.get_upload_file(file_name, overwrite=overwrite)
        data_response = ResponseModel(**APIUtilities.converting_to_json(response))
        response = APIYandex.put_upload_file(data_response.href, file_path)
        return response
