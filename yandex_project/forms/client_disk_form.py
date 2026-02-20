from py_selenium_auto.forms.form import Form
from py_selenium_auto_core.locator.locator import Locator
from py_selenium_auto.elements.button import Button
from py_selenium_auto.browsers.browser_services import BrowserServices
from selenium.webdriver import ActionChains
from py_selenium_auto.elements.link import Link
from yandex_project.enums.attribute import Attribute


class ClientDiskForm(Form):
    __list_item = Locator.by_xpath("//*[contains(@class,'listing-item__title')]")
    __trash_button = Button(Locator.by_xpath("//*[@id='/trash']"), "Trash")
    __delete_button = Button(Locator.by_xpath("//*[contains(@class,'Button2_view_action')]"), "Delete")
    __close_button = Button(Locator.by_xpath("//*[contains(@class,'slider__button_close')]"), "Close")
    __image = Link(Locator.by_xpath("//*[@aria-hidden='false']//img"), "Upload Image")
    __notification = Button(Locator.by_xpath("//*[@data-test-id='notification']"), "Notification")

    def __init__(self):
        super().__init__(Locator.by_xpath("//*[@class='client-listing']"), "Client Disk Form")

    def _get_list_item(self):
        return self._element_factory.find_elements(Button, self.__list_item)

    def _get_item_by_name(self, name):
        return next((i for i in self._get_list_item() if i.get_attribute(Attribute.ARIA_LABEL.value) == name), None)

    def get_list_name_item(self):
        return [i.get_attribute(Attribute.ARIA_LABEL.value) for i in self._get_list_item()]

    def wait_upload_file(self, file_name):
        BrowserServices.Instance.conditional_wait.wait_for_true(
            function=lambda: file_name in self.get_list_name_item())

    def click_item(self, name):
        button = self._get_item_by_name(name)
        button.mouse_actions.double_click()

    def delete_item(self, name):
        item = self._get_item_by_name(name)
        actions = ActionChains(BrowserServices.Instance.browser.driver)
        actions.drag_and_drop(item.get_element(), self.__trash_button.get_element()).perform()

    def click_delete_button(self):
        self.__delete_button.state.wait_for_displayed()
        self.__delete_button.click()

    def click_close_button(self):
        self.__close_button.state.wait_for_displayed()
        self.__close_button.click()

    def get_source_image(self):
        return self.__image.get_attribute(Attribute.SRC.value)

    def wait_notification(self):
        self.__notification.state.wait_for_displayed()
