import os
from py_selenium_auto_core.utilities.root_path_helper import RootPathHelper
from py_selenium_auto_core.utilities.file_reader import FileReader
from pathlib import Path


class FactoryPath:

    @staticmethod
    def get_resource_file(file_name):
        return FileReader.get_resource_file_path(str(Path(file_name)), RootPathHelper.calling_root_path())

    @staticmethod
    def update_extension_file(file_name, extension):
        name = os.path.splitext(file_name)[0]
        return name + extension
