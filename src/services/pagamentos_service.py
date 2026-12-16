
from src.models.pagamentos.pagamentos import Pagamento

from src.repository.pagamento_repository import PagamentosRepository



class PagamentoService:

    def __init__(self):
        self.pagamento_repository = PagamentosRepository()

    def inserir_pagamentos(self, pagamentos: Pagamento) -> dict:
        return self.pagamento_repository.inserir_pagamentos(pagamentos)