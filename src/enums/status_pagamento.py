
from enum import Enum

class StatusPagamento(str, Enum):
    PENDENTE = "pendente"
    CANCELADO = "cancelado"
    PAGO = "pago"