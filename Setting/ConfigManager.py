import os
import sys
sys.path.append(os.path.dirname(__file__))
from Utility.ReaderJson import ReaderJson
from ConfigModel import ConfigModel


class ConfigManager:

    __model = None

    @staticmethod
    def __create_config_model():
        dict_config = ReaderJson().read_file("Setting/config.json")
        ConfigManager.__model = ConfigModel(**dict_config)

    @staticmethod
    def get_config_model():
        if ConfigManager.__model is None:
            ConfigManager.__create_config_model()
        return ConfigManager.__model
