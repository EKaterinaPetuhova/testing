from yandex_project.configurations.environment import Environment


class Configuration:
    START_URL = "start_url"
    API_URL = "api_url"
    HEADERS = "headers"

    @classmethod
    def start_url(cls):
        return Environment.current_environment().get(cls.START_URL)

    @classmethod
    def api_url(cls):
        return Environment.current_environment().get(cls.API_URL)

    @classmethod
    def headers(cls):
        return Environment.current_environment().get(cls.HEADERS)
