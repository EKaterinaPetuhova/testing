from py_selenium_auto_core.logging.logger import Logger
from json import JSONDecodeError


class APIUtilities:
    EMPTY_JSON = "{}"

    @staticmethod
    def is_empty_response(response):
        return response.text == APIUtilities.EMPTY_JSON

    @staticmethod
    def converting_to_json(response):
        try:
            Logger.info("Type of data is json")
            return response.json()
        except JSONDecodeError as e:
            Logger.error(f"Failed to parse JSON: {e}")
            return None
