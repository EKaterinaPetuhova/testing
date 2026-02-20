from rest_api.configurations.environment import Environment


class Configuration:

    @classmethod
    def api_url(cls):
        return Environment.current_environment().get("apiUrl")
