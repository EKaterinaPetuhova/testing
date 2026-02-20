from py_selenium_auto_core.logging.logger import Logger
from rest_api.models.response_info import ResponseInfo
from rest_api.utility.api_utilities import APIUtilities
from rest_api.configurations.data_manager import DataManager
from rest_api.models.user_model import UserModel
from rest_api.models.post_data import PostData
from rest_api.utility.generator import Generator
from http import HTTPStatus
from rest_api.api_clients.posts_api import PostsApi
from rest_api.api_clients.users_api import UsersApi


class TestCase1:

    def test_case(self, setup):
        data_test = DataManager.get_data_model()

        Logger.info("Step 1. Get - request all messages")
        response = PostsApi.get_request_all()
        Logger.info(f"Status code response = {HTTPStatus.OK.value}")
        assert response.status_code == HTTPStatus.OK.value, f"The status code is not  {HTTPStatus.OK.value}"
        data_response = APIUtilities.converting_to_json(response)
        assert type(data_response) == list, "The response is not json list"
        responses = [ResponseInfo(**i) for i in data_response]
        Logger.info("Checking data sorting by ID")
        assert [i.id for i in responses] == sorted([i.id for i in responses]), "The list is not sorted by id"

        Logger.info("Step 2. Get - request messages by id")
        response = PostsApi.get_request_by_id(data_test.valid_get_id)
        Logger.info(f"Status code response = {HTTPStatus.OK.value}")
        assert response.status_code == HTTPStatus.OK.value, f"The status code is not {HTTPStatus.OK.value}"
        data_response = ResponseInfo(**APIUtilities.converting_to_json(response))
        Logger.info("Comparison of test data and response data")
        assert data_response.userId == data_test.valid_get_userId, "UserId is not equal to the test data"
        assert data_response.id == data_test.valid_get_id, "Id is not equal to the test data"
        assert data_response.title, "Title is empty or doesn't exist"
        assert data_response.body, "Body is empty or doesn't exist"

        Logger.info("Step 3. Get - request messages by invalid id")
        response = PostsApi.get_request_by_id(data_test.invalid_get_id)
        Logger.info(f"Status code response = {HTTPStatus.NOT_FOUND.value}")
        assert response.status_code == HTTPStatus.NOT_FOUND.value, f"The status code is not {HTTPStatus.NOT_FOUND.value}"
        Logger.info("Response body is empty")
        assert APIUtilities.is_empty_response(response), "Body is not empty"

        Logger.info("Step 4. Post - request with random data")
        data_random = PostData(userId=data_test.created_userId, title=Generator.generate_text(),
                               body=Generator.generate_text())
        response = PostsApi.post_request(data_random.model_dump())
        Logger.info(f"Status code response = {HTTPStatus.CREATED.value}")
        assert response.status_code == HTTPStatus.CREATED.value, f"The status code is not {HTTPStatus.CREATED.value}"
        Logger.info("Comparison of request data and response data")
        data_response = PostData(**APIUtilities.converting_to_json(response))
        assert ResponseInfo(**APIUtilities.converting_to_json(response)).id, "Id is doesn't exist"
        assert data_random.model_dump() == data_response.model_dump(), "The created object does not contain test data"

        Logger.info("Step 5. Get - request all users")
        response = UsersApi.get_request_all()
        Logger.info(f"Status code response = {HTTPStatus.OK.value}")
        assert response.status_code == HTTPStatus.OK.value, f"The status code is not {HTTPStatus.OK.value}"
        data_response = APIUtilities.converting_to_json(response)
        assert type(data_response) == list, "The response is not json list"
        users = [UserModel(**i) for i in data_response]
        user = next((i for i in users if i.id == data_test.get_user_by_id), None)
        Logger.info("Comparison of test data and response data")
        assert user.model_dump() == data_test.user.model_dump(), "The object does not contain test data"

        Logger.info("Step 6. Get - request user by id")
        response = UsersApi.get_request_by_id(data_test.get_user_by_id)
        Logger.info(f"Status code response = {HTTPStatus.OK.value}")
        assert response.status_code == HTTPStatus.OK.value, f"The status code is not {HTTPStatus.OK.value}"
        Logger.info("Comparison of response data and previous response data")
        assert UserModel(
            **APIUtilities.converting_to_json(response)).model_dump() == user.model_dump(), "Data doesn't match"
