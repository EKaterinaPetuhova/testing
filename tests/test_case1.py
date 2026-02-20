from http import HTTPStatus
from py_selenium_auto.browsers.browser_services import BrowserServices
from py_selenium_auto_core.logging.logger import Logger
from yandex_project.forms.home_form import HomeForm
from yandex_project.forms.login_form import LoginForm
from yandex_project.configurations.data_manager import DataManager
from yandex_project.forms.push_code_form import PushCodeForm
from yandex_project.forms.client_disk_form import ClientDiskForm
from yandex_project.api_clients.api_yandex import APIYandex
from yandex_project.utility.api_utilities import APIUtilities
from yandex_project.utility.factory_path import FactoryPath
from yandex_project.utility.generator import Generator
from yandex_project.forms.file_form import FileForm
from yandex_project.models.trash_list_model import TrashListModel
from yandex_project.steps.send_request_step import SendRequestStep
import os


class TestCase1:

    def test_case(self, setup):
        data = DataManager.get_data_model()

        Logger.info("Step 1. Go to website")
        home_form = HomeForm()
        assert home_form.state.is_displayed(), "Home form is not displayed"
        home_form.click_login_button()

        Logger.info("Step 2. Authorization")
        login_form = LoginForm()
        assert login_form.state.is_displayed(), "Login form is not displayed"
        login_form.type_login_input(data.login)
        login_form.click_login_button()
        push_code_form = PushCodeForm()
        push_code_form.click_push_code_input()
        client_disk_form = ClientDiskForm()
        client_disk_form.state.wait_for_displayed()

        Logger.info("Step 3. Adding a text file with random text to the API request")
        file_path, random_text = Generator.get_text_file(data.text_file)
        response = SendRequestStep.upload_file(data.text_file, file_path)
        assert response.status_code == HTTPStatus.CREATED, f"The status code is not {HTTPStatus.CREATED.value}"
        client_disk_form.wait_upload_file(data.text_file)
        os.remove(file_path)

        Logger.info("Step 4. Checking the downloaded file")
        assert data.text_file in client_disk_form.get_list_name_item(), f"{data.text_file} is not in yandex disk"

        Logger.info("Step 5. Checking file contents")
        client_disk_form.click_item(data.text_file)
        file_form = FileForm()
        BrowserServices.Instance.browser.tabs.switch_to_last_tab()
        assert file_form.get_text_form() == random_text, "The file text does not match the random text"
        BrowserServices.Instance.browser.tabs.close_tab()

        Logger.info("Step 6. Changing extension")
        updated_file = FactoryPath.update_extension_file(data.text_file, data.new_extension)
        response = APIYandex.post_move(data.text_file, updated_file)
        assert response.status_code == HTTPStatus.CREATED, f"The status code is not {HTTPStatus.CREATED.value}"

        Logger.info("Step 7. Checking the new extension")
        client_disk_form.wait_upload_file(updated_file)
        assert updated_file in client_disk_form.get_list_name_item(), f"{updated_file} is not in yandex disk"

        Logger.info("Step 8. Uploading image")
        file_path = FactoryPath.get_resource_file(data.image_file)
        response = SendRequestStep.upload_file(data.image_file, file_path, overwrite=True)
        assert response.status_code == HTTPStatus.CREATED, f"The status code is not {HTTPStatus.CREATED.value}"
        client_disk_form.wait_upload_file(data.image_file)
        BrowserServices.Instance.browser.navigate.refresh()

        Logger.info("Step 9. Checking image")
        client_disk_form.state.wait_for_displayed()
        client_disk_form.click_item(data.image_file)
        assert data.image_file in client_disk_form.get_source_image(), f"The image on the disc is not {data.image_file}"
        client_disk_form.click_close_button()

        Logger.info("Step 10. Drag the image to the trash")
        client_disk_form.delete_item(data.image_file)
        client_disk_form.click_delete_button()
        client_disk_form.wait_notification()

        Logger.info("Step 11. Checking trash file")
        response = APIYandex.get_trash_file()
        data_response = TrashListModel(**APIUtilities.converting_to_json(response))
        delete_file = next((i for i in data_response.embedded.items if i.name == data.image_file), None)
        assert delete_file, "The file is not in the trash"

        Logger.info("Step 12. File recovery")
        response = APIYandex.put_restore_file(delete_file.path)
        assert response.status_code == HTTPStatus.CREATED, "The file is not restored"

        Logger.info("Step 13. Checking file recovery")
        client_disk_form.wait_upload_file(data.image_file)
        assert data.image_file in client_disk_form.get_list_name_item(), f"{data.image_file} is not in yandex disk"

        Logger.info("Step 14. Permanently delete a file")
        response = APIYandex.delete_file(data.image_file, permanently=True)
        assert response.status_code == HTTPStatus.NO_CONTENT, f"The status code is not {HTTPStatus.NO_CONTENT.value}"

        Logger.info("Step 15. Checking file deletion")
        BrowserServices.Instance.browser.navigate.refresh()
        assert data.image_file not in client_disk_form.get_list_name_item(), f"{data.image_file} is in yandex disk"
