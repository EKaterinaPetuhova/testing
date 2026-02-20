import json
from pathlib import Path
from Setting.AppLogger import AppLogger
from Utility.StringUtils import StringUtils


class ReaderJson:

    @staticmethod
    def read_file(name_file):
        try:
            AppLogger.info(f"Open file {name_file}")
            file = open(Path(__file__).parent.parent / name_file)
            info = json.load(file)
            file.close()
            return info
        except FileNotFoundError:
            StringUtils.log_and_raise(f"File not found: {name_file}", FileNotFoundError)
