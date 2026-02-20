import random
import string
from Setting.AppLogger import AppLogger
from Data.UserModel import UserModel


class StringUtils:

    @staticmethod
    def generate_text():
        length = random.randint(1, 10)
        letters = string.ascii_letters + string.digits
        return ''.join(random.choice(letters) for i in range(length))

    @staticmethod
    def log_and_raise(message, exception):
        AppLogger.info(message)
        raise exception(message)

    @staticmethod
    def get_user_model(user_str):
        parts = user_str.split('\n')
        user = UserModel(
            first_name=parts[0],
            last_name=parts[1],
            age=int(parts[2]),
            email=parts[3],
            salary=int(parts[4]),
            department=parts[5]
        )
        return user
