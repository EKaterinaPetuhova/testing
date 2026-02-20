from Page.BasePage import BasePage
from Element.Button import Button
from Element.Input import Input
from Setting.AppLogger import AppLogger


class FormPage(BasePage):

    __first_name_input = Input("//*[@id='firstName']", "First Name Input")
    __last_name_input = Input("//*[@id='lastName']", "Last Name Input")
    __age_input = Input("//*[@id='age']", "Age Input")
    __email_input = Input("//*[@id='userEmail']", "Email Input")
    __salary_input = Input("//*[@id='salary']", "Salary Input")
    __department_input = Input("//*[@id='department']", "Department Input")
    __submit_button = Button("//*[@id='submit']", "Submit")

    def __init__(self):
        super().__init__("//*[@id='submit']", "Form Page")

    def filling(self, data):
        AppLogger.info("Filling form")
        self.__first_name_input.click()
        self.__first_name_input.type(data.first_name)
        self.__last_name_input.click()
        self.__last_name_input.type(data.last_name)
        self.__age_input.click()
        self.__age_input.type(data.age)
        self.__email_input.click()
        self.__email_input.type(data.email)
        self.__salary_input.click()
        self.__salary_input.type(data.salary)
        self.__department_input.click()
        self.__department_input.type(data.department)

    def click_submit(self):
        self.__submit_button.click()
