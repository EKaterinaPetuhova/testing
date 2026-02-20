from enum import Enum


class Endpoint(Enum):
    RESOURCES = "resources/"
    UPLOAD = "upload/"
    MOVE = "move/"
    TRASH = "trash/"
    RESTORE = "restore/"
