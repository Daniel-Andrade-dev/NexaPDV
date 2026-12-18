
from src.models.pagamentos.pagamentos import Pagamento
from src.models.venda.venda import VendaFinalizada

from src.repository.pagamento_repository import PagamentosRepository

from src.funcs.erros_retornados import error, temErros

from src.enums.status_pagamento import StatusPagamento

from datetime import datetime

class PagamentoService:

    def __init__(self):
        self.pagamento_repository = PagamentosRepository()

    def inserir_pagamentos(self, pagamento: Pagamento) -> dict:

        if not isinstance(pagamento, Pagamento):
            return error(status=400, error=True, msg="Objeto inválido. Esperado tipo Pagamento")

        return self.pagamento_repository.inserir_pagamentos(pagamento)

    # A função recebe o ID da venda finalizada, poís quando finaliza a venda o repository retorna o ID da venda.
    # Caso for pega pelo objeto irá retorna None, poís o objeto da venda ainda está sendo criado.
    def atualizar_dados_pagamento(self, venda_finalizada_id: int, venda_finalizada: VendaFinalizada, pagamento: Pagamento) -> dict:

        if not isinstance(pagamento, Pagamento):
            return error(status=400, error=True, msg="Objeto inválido. Esperado tipo Pagamento")

        dados_pagamento = {
            "pagamento_id": pagamento.pagamento_id,
            "venda_finalizada_id": venda_finalizada_id,
            "forma_pagamento": venda_finalizada.forma_pagamento,
            "feito_em": datetime.now().strftime("%d-%m-%YT%H:%M"),
            "valor_pago_centavos": venda_finalizada.valor_pago_centavos
        }

        return self.pagamento_repository.atualizar_dados_pagamento(dados_pagamento)

    def buscar_pagamento_id(self, pagamento_id: int) -> dict:

        pagamento_buscado = self.pagamento_repository.buscar_pagamentos_id(pagamento_id)

        if pagamento_buscado is None:
            return error(status=404, error=True, msg="Pagamento ID não encontrado")
        
        return pagamento_buscado

    def cancelamento_pagamento(self, pagamento_id: int) -> dict:

        if not pagamento_id:
            return error(status=400, error=True, msg="O ID do pagamento e obrigatório")

        pagamento_buscado = self.buscar_pagamento_id(pagamento_id)

        if temErros(pagamento_buscado):
            return pagamento_buscado

        if pagamento_buscado['status'] == StatusPagamento.PAGO:
            return error(status=400, error=True, msg="Não é possível cancelar pagamentos PAGOS")

        if pagamento_buscado['status'] == StatusPagamento.CANCELADO:
            return error(status=400, error=True, msg="O pagamento já está CANCELADO")

        return self.pagamento_repository.cancelamento_pagamento(pagamento_buscado['pagamento_id'])


    def total_pagamentos_feitos(self, caixa_id: int) -> list[dict]:
        return self.pagamento_repository.total_pagamentos_feitos(caixa_id)