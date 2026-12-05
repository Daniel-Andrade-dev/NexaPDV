from dataclasses import dataclass
from src.enums.forma_pagamento import FormaPagamentos
from src.enums.status_venda import StatusVenda
from datetime import datetime


"""
Adicionar na class VendaIniciada
1 - Subtotal
2 - Desconto
3 - Total 
"""

# Recebendo a propria classe VendaIniciada
@dataclass
class VendaIniciada:
    venda_iniciada_id: int 
    quantidade_venda: int
    horario_iniciada: datetime
    data_iniciada: datetime
    status: StatusVenda = StatusVenda.ABERTA

    @classmethod
    def from_dict(cls, dados: dict, venda_iniciada_id: int) -> VendaIniciada:
        return cls(
            venda_iniciada_id=venda_iniciada_id or dados['venda_iniciada_id'],
            quantidade_venda=dados['quantidade_venda'],
            horario_iniciada=dados['horario_iniciada'],
            data_iniciada=dados['data_iniciada'],
            status=dados['status']
        )

@dataclass
class VendaFinalizada:
    venda_finalizada_id: int 
    forma_pagamento: FormaPagamentos
    valor_total_centavos: int 
    valor_pago_centavos: int
    status: StatusVenda = StatusVenda.CONCLUIDA