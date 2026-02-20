from py_selenium_auto.forms.form import Form
from py_selenium_auto_core.locator.locator import Locator
from py_selenium_auto.elements.button import Button
from py_selenium_auto.elements.text_box import TextBox


class LoginForm(Form):
    __login_button = Button(Locator.by_xpath("//*[@id='passp:sign-in']"), "Login")
    __login_input = TextBox(Locator.by_xpath("//*[@id='passp-field-login']"), "Login")

    def __init__(self):
        super().__init__(Locator.by_xpath("//*[@class='passp-login-form']"), "Login Form")

    def click_login_button(self):
        self.__login_button.click_and_wait()

    def type_login_input(self, login):
        self.__login_input.click()
        self.__login_input.type(login)
