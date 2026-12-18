
from src.models.caixa.fechamento_caixa import FechamentoCaixa

from src.services.sangria_service import SangriaCaixaService
from src.services.pagamentos_service import PagamentoService
from src.services.caixa_service import CaixaService

from src.validator.validator import Validator
from src.validator.validator import ValidatorCaixa

from src.repository.fechamento_caixa_repository import FechamentoCaixaRepository

from src.funcs.erros_retornados import error, temErros

class FechamentoCaixaService:

    def __init__(self):
        self.sangria_service = SangriaCaixaService()
        self.pagamentos_service = PagamentoService()
        self.caixa_service = CaixaService()

    def calcular_valor_esperado(self, valor_gaveta_centavos, pagamentos_dinheiro, sangrias):
        return valor_gaveta_centavos + pagamentos_dinheiro - sangrias

    def calcular_diferenca(self, valor_esperado, valor_contado):
        return valor_contado - valor_esperado

    def fechamento_caixa(self, dados: dict):

        if not Validator().validar_negativos([dados['valor_contado_centavos']]):
            return error(status=400, error=True, msg="Informe valores acima de 0")
        
        caixa_validado = ValidatorCaixa().validar_status_fechamento(dados['caixa_id'])

        if temErros(caixa_validado):
            return caixa_validado

        total_sangrias = self.sangria_service.total_sangrias_feitas(dados['caixa_id'])
        pagamentos = self.pagamentos_service.total_pagamentos_feitos(dados['caixa_id'])
        pagamentos_dinheiro = 0
        
        for pagamento in pagamentos:
            if pagamento['forma_pagamento'] == "dinheiro":
                pagamentos_dinheiro = pagamento['valor']


        valor_esperado = self.calcular_valor_esperado(
            caixa_validado['valor_gaveta_centavos'], 
            pagamentos_dinheiro, 
            total_sangrias['valor_total_sangrias']
        )
        diferenca = self.calcular_diferenca(valor_esperado, dados['valor_contado_centavos'])

        fechamento_caixa_obj = FechamentoCaixa(
            fechamento_id=None,
            caixa_id=caixa_validado['caixa_id'],
            valor_esperado_centavos=valor_esperado,
            valor_contado_centavos=dados['valor_contado_centavos'],
            diferenca_centavos=diferenca
        )

        return FechamentoCaixaRepository().fechamento_caixa(fechamento_caixa_obj)