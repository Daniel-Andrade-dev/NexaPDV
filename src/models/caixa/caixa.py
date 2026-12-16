from dataclasses import dataclass
from src.enums.status_caixa import StatusCaixa


@dataclass
class Caixa:
    caixa_id: int 
    nome: str 
    valor_gaveta_centavos: int 
    status: StatusCaixa = StatusCaixa.FECHADO

    @classmethod
    def from_dict(cls, dados: dict, caixa_id: int) -> Caixa:
        return cls(
            caixa_id=dados.get("caixa_id", caixa_id),
            nome=dados.get("nome", None),
            valor_gaveta_centavos=dados.get("valor_gaveta_centavos", 0),
            status=dados.get("status", StatusCaixa.FECHADO)
        )