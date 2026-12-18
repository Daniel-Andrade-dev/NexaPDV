from dataclasses import dataclass
from src.enums.forma_pagamento import FormaPagamentos
from src.enums.status_venda import StatusVenda
from datetime import datetime


@dataclass
class VendaIniciada:
    venda_iniciada_id: int 
    quantidade_venda: int
    iniciada_em: datetime = datetime.now().strftime("%d-%m-%YT%H:%M")
    status: StatusVenda = StatusVenda.ABERTA

    @classmethod
    def from_dict(cls, dados: dict, venda_iniciada_id: int) -> VendaIniciada:
        return cls(
            venda_iniciada_id=dados.get("venda_iniciada_id", venda_iniciada_id),
            quantidade_venda=dados.get("quantidade_venda", 0),
            iniciada_em=dados.get("iniciada_em", datetime.now().strftime("%d-%m-%YT%H:%M")),
            status=dados.get("status", StatusVenda.ABERTA)
        )

@dataclass
class VendaFinalizada:
    venda_finalizada_id: int 
    forma_pagamento: FormaPagamentos
    valor_total_centavos: int 
    valor_pago_centavos: int
    finalizada_em: datetime = datetime.now().strftime("%d-%m-%YT%H:%M")
    status: StatusVenda = StatusVenda.CONCLUIDA