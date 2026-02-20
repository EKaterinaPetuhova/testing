from selenium.webdriver.common.by import By
from Page.BasePage import BasePage
from Element.Button import Button
from Page.FormPage import FormPage
from Utility.StringUtils import StringUtils
from Setting.WebDriver import WebDriver


class WebTablesPage(BasePage):

    __add_button = Button("//*[@id='addNewRecordButton']", "Add Button")
    user_form = FormPage()
    __rows = "//*[@class='rt-tr-group']"

    def __init__(self):
        super().__init__("//*[@class='web-tables-wrapper']", "Web Tables Page")

    def click_add(self):
        self.__add_button.click()

    def filling_form(self, data):
        self.user_form.filling(data)
        self.user_form.click_submit()

    def get_data_table(self):
        rows = WebDriver().instance.find_elements(By.XPATH, self.__rows)
        users = []
        for i in rows:
            if len(i.text) > 7:
                users.append(StringUtils.get_user_model(i.text))
        return users

    def click_delete(self, data):
        users = [i.model_dump() for i in self.get_data_table()]
        Button(f"//*[@id='delete-record-{users.index(data) + 1}']", "Delete Button").click()
