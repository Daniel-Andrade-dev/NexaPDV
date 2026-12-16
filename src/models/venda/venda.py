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
            venda_iniciada_id=dados.get("venda_iniciada_id", venda_iniciada_id),
            quantidade_venda=dados.get("quantidade_venda", 0),
            horario_iniciada=dados.get("horario_iniciada", datetime.now().strftime("%H:%M")),
            data_iniciada=dados.get("data_iniciada", datetime.now().strftime("%d/%m/%Y")),
            status=dados.get("status", StatusVenda.ABERTA)
        )

@dataclass
class VendaFinalizada:
    venda_finalizada_id: int 
    forma_pagamento: FormaPagamentos
    valor_total_centavos: int 
    valor_pago_centavos: int
    status: StatusVenda = StatusVenda.CONCLUIDA