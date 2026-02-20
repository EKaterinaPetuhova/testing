import os
import pytest
import logging
from py_selenium_auto_core.logging.logger import Logger
from py_selenium_auto_core.utilities.root_path_helper import RootPathHelper
from pathlib import Path


@pytest.fixture(scope="function")
def setup():
    work_dir = RootPathHelper.current_root_path(__file__)
    os.chdir(work_dir)
    log_dir = os.path.join(Path(RootPathHelper.calling_root_path()).parent, "Log")
    os.makedirs(log_dir, exist_ok=True)
    open(os.path.join(log_dir, "log.log"), 'w').close()
    Logger.info(f'Setting work_dir: {work_dir}')

    for log_name in ["urllib3.connectionpool"]:
        logger = logging.getLogger(log_name)
        logger.disabled = True

    Logger.info("Setup startup config")
    yield
