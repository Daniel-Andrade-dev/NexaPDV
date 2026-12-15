from dataclasses import dataclass
from datetime import datetime


@dataclass
class SangriaCaixa:
    sangria_id: int
    caixa_id: int 
    valor_sangria_centavos: int 
    criada_em: datetime

    @classmethod
    def from_dict(cls, dados: dict, sangria_id: int) -> SangriaCaixa:
        return cls(
            sangria_id=dados.get("sangria_id", sangria_id),
            caixa_id=dados.get("caixa_id", None),
            valor_sangria_centavos=dados.get("valor_sangria_centavos", 0),
            criada_em=dados.get("criada_em", datetime.now().strftime("%d-%m-%YT%H:%M"))
        )