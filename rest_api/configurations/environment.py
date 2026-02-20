from pathlib import Path
from py_selenium_auto_core.utilities.json_settings_file import JsonSettingsFile
from py_selenium_auto_core.utilities.root_path_helper import RootPathHelper


class Environment:
    ENVIRONMENT = "environment"
    STAGE = "stage"
    FILE_CONFIG = "config.json"

    @classmethod
    def current_environment(cls):
        env_sub_path = str(Path(cls.ENVIRONMENT, cls.STAGE, cls.FILE_CONFIG))
        return JsonSettingsFile(env_sub_path, RootPathHelper.current_root_path(__file__))
