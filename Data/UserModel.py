from pydantic import BaseModel


class UserModel(BaseModel):

    first_name: str
    last_name: str
    age: int
    email: str
    salary: int
    department: str
