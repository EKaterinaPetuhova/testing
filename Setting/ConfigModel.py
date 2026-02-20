from pydantic import BaseModel
from typing import List


class ConfigModel(BaseModel):

    browser: str
    url: str
    options: List[str]
    load_strategy: str
    timeout: int
