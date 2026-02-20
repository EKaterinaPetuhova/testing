from pydantic import BaseModel


class ResponseModel(BaseModel):
    method: str
    href: str
    templated: bool
    operation_id: str
