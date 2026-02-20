from faker import Faker
from yandex_project.utility.factory_path import FactoryPath


class Generator:

    @staticmethod
    def get_random_text():
        return Faker().text()

    @staticmethod
    def get_text_file(name_file):
        file_path = FactoryPath.get_resource_file(name_file)
        random_text = Generator.get_random_text()
        with open(file_path, "w") as file:
            file.write(random_text)
        return file_path, random_text
