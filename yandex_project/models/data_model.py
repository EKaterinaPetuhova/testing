from pydantic import BaseModel


class DataModel(BaseModel):
    login: str
    text_file: str
    image_file: str
    new_extension: str
