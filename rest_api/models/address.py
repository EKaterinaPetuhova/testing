from pydantic import BaseModel
from rest_api.models.geo import Geo


class Address(BaseModel):
    street: str
    suite: str
    city: str
    zipcode: str
    geo: Geo
