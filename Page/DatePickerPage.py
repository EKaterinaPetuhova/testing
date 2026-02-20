from Page.BasePage import BasePage
from Element.Input import Input
from Element.Button import Button


class DatePickerPage(BasePage):

    __date_input = Input("//*[@id='datePickerMonthYearInput']", "Date Input")
    __time_input = Input("//*[@id='dateAndTimePickerInput']", "Time Input")
    __select_month_button = Button("//*[@class='react-datepicker__month-select']", "Select Month")
    __select_year_button = Button("//*[@class='react-datepicker__year-select']", "Select Years")

    def __init__(self):
        super().__init__("//*[@id='datePickerContainer']", "Date Picker Page")

    def get_date(self):
        return self.__date_input.get_value()

    def get_time_and_date(self):
        return self.__time_input.get_value()

    def set_date(self, day, month, year):
        self.__date_input.click()
        self.__select_month_button.click()
        Button(f"//option[contains(.,'{month}')]", f"{month}").click()
        self.__select_year_button.click()
        Button(f"//*[@value='{year}']",f"{year}").click()
        self.__select_year_button.click()
        Button(f"//*[contains(@aria-label,'{day}')]", f"{day}").click()
