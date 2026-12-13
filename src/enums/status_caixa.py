from enum import Enum

class StatusCaixa(str, Enum):
    LIVRE = "livre"
    FECHADO = "fechado"