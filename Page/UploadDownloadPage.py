from Page.BasePage import BasePage
from Element.Button import Button
from Element.Input import Input
from Element.Label import Label


class UploadDownloadPage(BasePage):

    __download_button = Button("//*[@id='downloadButton']", "Download Button")
    __choose_file_input = Input("//*[@id='uploadFile']", "Choose File Input")
    __file_path = Label("//*[@id='uploadedFilePath']", "File Path")

    __download = "download"

    def __init__(self):
        super().__init__("//*[@id='downloadButton']", "Upload and Download Page")

    def click_download(self):
        self.__download_button.click()

    def get_name_file(self):
        return self.__download_button.get_attribute(self.__download)

    def choose_file(self, file_path):
        self.__choose_file_input.type(file_path)

    def get_file_path(self):
        return self.__file_path.get_text()
