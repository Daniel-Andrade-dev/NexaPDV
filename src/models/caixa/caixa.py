from dataclasses import dataclass
from src.enums.status_caixa import StatusCaixa
from datetime import datetime
from src.enums.forma_pagamento import FormaPagamentos

# REFATORAR TUDO
@dataclass
class Caixa:
    caixa_id: int
    valor_inicial_centavos: int
    horario_aberto: datetime
    data_aberto: datetime
    status: StatusCaixa = StatusCaixa.FECHADO

    @classmethod
    def from_dict(cls, dados: dict, caixa_id: int) -> Caixa:
        return cls(
            caixa_id=caixa_id or dados['caixa_id'],
            valor_inicial_centavos=dados['valor_inicial_centavos'],
            horario_aberto=dados['horario_aberto'],
            data_aberto=dados['data_aberto'],
            status=dados['status']
        )
    
@dataclass
class PagamentosCaixa:
    pagamento_id: int 
    caixa_id: int
    forma_pagamento: FormaPagamentos
    valor_total_venda_centavos: int
    valor_pago_centavos: int

    @classmethod
    def from_dict(cls, dados: dict, pagamento_id: int):
        return cls(
            pagamento_id=pagamento_id or dados['pagamento_id'],
            caixa_id=dados['caixa_id'],
            forma_pagamento=dados['forma_pagamento'],
            valor_total_venda_centavos=dados['valor_total_venda_centavos'],
            valor_pago_centavos=dados['valor_pago_centavos']
        )

@dataclass
class FechamentosCaixa:
    fechamento_id: int
    caixa_id: int
    valor_esperado_centavos: int
    valor_contado_centavos: int 
    diferenca_centavos: int 
    data_fechamento: datetime
    horario_fechamento: datetime


@dataclass
class Sangrias:
    sangria_id: int
    caixa_id: int 
    valor_retirado_centavos: int
    data_sangria: datetime
    horario_sangria: datetime


    @classmethod
    def from_dict(cls, dados: dict, sangria_id: int) -> Sangrias:
        return cls(
            sangria_id=sangria_id or dados['sangria_id'],
            caixa_id=dados['caixa_id'],
            valor_retirado_centavos=dados['valor_retirado_centavos'],
            data_sangria=dados['data_sangria'],
            horario_sangria=dados['horario_sangria']
        )
