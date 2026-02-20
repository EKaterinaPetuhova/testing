import logging


class AppLogger:

    __initialized = False

    @staticmethod
    def __setup_logger():
        if not AppLogger.__initialized:
            logger = logging.getLogger()
            logger.setLevel(logging.INFO)
            formatter = logging.Formatter("%(asctime)s %(levelname)s %(message)s")
            file_handler = logging.FileHandler(filename="app.log", mode="w", encoding="utf-8")
            file_handler.setFormatter(formatter)
            logger.addHandler(file_handler)
            AppLogger.__initialized = True

    @staticmethod
    def info(message):
        AppLogger.__setup_logger()
        logging.info(message)
