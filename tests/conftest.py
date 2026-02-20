import pytest
from py_selenium_auto_core.logging.logger import Logger
import os
import logging
from pathlib import Path
from py_selenium_auto_core.utilities.root_path_helper import RootPathHelper
from py_selenium_auto.browsers.browser_services import BrowserServices
from yandex_project.browser.custom_startup import CustomStartup
from yandex_project.configurations.configuration import Configuration


@pytest.fixture(scope="session")
def setup():
    work_dir = RootPathHelper.current_root_path(__file__)
    os.chdir(work_dir)

    log_dir = os.path.join(Path(RootPathHelper.calling_root_path()).parent, "Log")
    os.makedirs(log_dir, exist_ok=True)
    open(os.path.join(log_dir, "log.log"), 'w').close()
    Logger.info(f'Setting work_dir: {work_dir}')

    for log_name in [
        "selenium.webdriver.remote.remote_connection",
        "selenium.webdriver.common.selenium_manager",
        "urllib3.connectionpool",
    ]:
        logger = logging.getLogger(log_name)
        logger.disabled = True

    BrowserServices.Instance.set_startup(CustomStartup())
    BrowserServices.Instance.browser.go_to(Configuration.start_url())
    yield
    BrowserServices.Instance.browser.quit()
