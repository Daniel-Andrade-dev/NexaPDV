from dataclasses import dataclass

from src.enums.status_pagamento import StatusPagamento

from src.enums.forma_pagamento import FormaPagamentos

from datetime import datetime

@dataclass
class Pagamento:
    pagamento_id: int
    caixa_id: int 
    venda_finalizada_id: int 
    forma_pagamento: FormaPagamentos
    valor_total_centavos: int 
    valor_pago_centavos: int 
    feito_em: datetime
    status: StatusPagamento = StatusPagamento.PENDENTE

    @classmethod
    def from_dict(cls, dados: dict, pagamento_id: int) -> Pagamento:
        return cls(
            pagamento_id=dados.get("pagamento_id", pagamento_id),
            caixa_id=dados.get("caixa_id", None),
            venda_finalizada_id=dados.get("venda_finalizada_id", None),
            forma_pagamento=dados.get("forma_pagamento", None),
            valor_total_centavos=dados.get("valor_total_centavos", 0),
            valor_pago_centavos=dados.get("valor_pago_centavos", 0),
            feito_em=dados.get("feito_em", datetime.now().strftime("%d-%m-%YT%H:%M")),
            status=dados.get("status", StatusPagamento.PENDENTE)
        )

