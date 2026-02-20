from py_selenium_auto.forms.form import Form
from py_selenium_auto_core.locator.locator import Locator
from py_selenium_auto.elements.button import Button


class HomeForm(Form):
    __login_button = Button(Locator.by_xpath("//*[@id='header-login-button']"), "Login")

    def __init__(self):
        super().__init__(Locator.by_xpath("//*[@data-test='panel']"), "Home Form")

    def click_login_button(self):
        self.__login_button.click_and_wait()
