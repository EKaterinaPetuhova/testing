import pytest
import sys
sys.path.append('..')
from Setting.WebDriver import WebDriver
from Setting.AppLogger import AppLogger
from Data.DataManager import DataManager


@pytest.fixture(scope="function")
def setup():
    AppLogger.info("Initializing driver")
    WebDriver().open()
    yield
    AppLogger.info("Quit driver")
    WebDriver().quit()

@pytest.fixture(scope="function")
def get_data():
    return DataManager.get_data_model()
