from dataclasses import dataclass

from datetime import datetime

@dataclass
class FechamentoCaixa:
    fechamento_id: int 
    caixa_id: int
    valor_contado_centavos: int 
    valor_esperado_centavos: int 
    diferenca_centavos: int 
    fechamento_em: datetime = datetime.now().strftime("%d-%m-%YT%H:%M")


    @classmethod
    def from_dict(cls, dados: dict, fechamento_id: int | None) -> FechamentoCaixa:
        return cls(
            fechamento_id=dados.get('fechamento_id', fechamento_id),
            caixa_id=dados.get('caixa_id', None),
            valor_contado_centavos=dados.get('valor_contado_centavos', 0),
            valor_esperado_centavos=dados.get('valor_esperado_centavos', 0),
            diferenca_centavos=dados.get('diferenca_centavos', 0),
            fechamento_em=dados.get('fechamento_em', datetime.now().strftime("%d-%m-%YT%H:%M"))
        )