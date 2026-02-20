import os
import sys
sys.path.append(os.path.dirname(__file__))
from Utility.ReaderJson import ReaderJson
from DataModel import DataModel


class DataManager:

    __model = None

    @staticmethod
    def __create_data_models():
        dict_data = ReaderJson().read_file("Data/data.json")
        DataManager.__model = DataModel(**dict_data)

    @staticmethod
    def get_data_model():
        if DataManager.__model is None:
            DataManager.__create_data_models()
        return DataManager.__model
