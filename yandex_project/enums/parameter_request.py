from enum import Enum


class ParameterRequest(Enum):
    PATH = "path"
    FROM = "from"
    OVERWRITE = "overwrite"
    NAME = "name"
    PERMANENTLY = "permanently"
