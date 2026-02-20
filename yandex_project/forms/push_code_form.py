from py_selenium_auto.forms.form import Form
from py_selenium_auto_core.locator.locator import Locator
from py_selenium_auto.elements.button import Button
from py_selenium_auto.elements.text_box import TextBox
from py_selenium_auto.browsers.browser_services import BrowserServices
from yandex_project.enums.attribute import Attribute


class PushCodeForm(Form):
    LEN_PUSH_CODE = 6

    __continue_button = Button(Locator.by_xpath("//*[@data-t='button:action']"), "Continue")
    __push_code_input = TextBox(Locator.by_xpath("//*[@id='passp-field-pushCode']"), "Push Code")

    def __init__(self):
        super().__init__(Locator.by_xpath("//*[@class='PushCodePage']"), "Push Code Form")

    def click_continue_button(self):
        self.__continue_button.click()

    def click_push_code_input(self):
        self.__push_code_input.wait_and_click()
        BrowserServices.Instance.conditional_wait.wait_for_true(
            function=lambda: len(self.__push_code_input.get_attribute(Attribute.VALUE.value)) == self.LEN_PUSH_CODE)
