import random
import string


class Generator:

    @staticmethod
    def generate_text(length=5):
        return ''.join(random.choice(string.ascii_letters) for i in range(length))
