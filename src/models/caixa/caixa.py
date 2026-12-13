from dataclasses import dataclass
from src.enums.status_caixa import StatusCaixa

# REFATORAR TUDO


@dataclass
class Caixa:
    caixa_id: int 
    nome: str 
    valor_gaveta_centavos: int 
    status: StatusCaixa = StatusCaixa.FECHADO

    @classmethod
    def from_dict(cls, dados: dict, caixa_id: int) -> Caixa:
        return cls(
            caixa_id=caixa_id or dados['caixa_id'],
            nome=dados['nome'],
            valor_gaveta_centavos=dados['valor_gaveta_centavos'],
            status=StatusCaixa(dados.get('status', StatusCaixa.FECHADO.value))
        )