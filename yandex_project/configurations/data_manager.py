from yandex_project.models.data_model import DataModel
from py_selenium_auto_core.utilities.json_settings_file import JsonSettingsFile
from py_selenium_auto_core.utilities.root_path_helper import RootPathHelper


class DataManager:
    FILE_DATA = "data.json"
    __model = None

    @classmethod
    def __create_data_model(cls):
        dict_data = JsonSettingsFile(cls.FILE_DATA, RootPathHelper.calling_root_path()).setting_json
        DataManager.__model = DataModel(**dict_data)

    @classmethod
    def get_data_model(cls):
        if not cls.__model:
            cls.__create_data_model()
        return cls.__model
