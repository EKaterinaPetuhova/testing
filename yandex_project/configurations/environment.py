from pathlib import Path
from py_selenium_auto.browsers.browser_services import BrowserServices
from py_selenium_auto_core.utilities.json_settings_file import JsonSettingsFile
from py_selenium_auto_core.utilities.root_path_helper import RootPathHelper


class Environment:
    ENVIRONMENT = "environment"
    FILE_CONFIG = "config.json"

    @classmethod
    def current_environment(cls):
        env_name = BrowserServices.Instance.service_provider.settings_file().get(cls.ENVIRONMENT)
        env_sub_path = str(Path(cls.ENVIRONMENT, env_name, cls.FILE_CONFIG))
        return JsonSettingsFile(env_sub_path, RootPathHelper.current_root_path(__file__))
