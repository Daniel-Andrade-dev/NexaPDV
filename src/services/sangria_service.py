
from src.models.caixa.sangria_caixa import SangriaCaixa

from src.funcs.erros_retornados import temErros, error

from src.repository.caixa_repository import CaixaRepository
from src.repository.sangria_repository import SangriaCaixaRepository

from src.validator.validator import ValidatorCaixa, Validator


class SangriaCaixaService:

    def __init__(self):
        self.caixa_repository = CaixaRepository()
        self.sangria_repository = SangriaCaixaRepository()

    # O valor da sangria não afeta o saldo do caixa, apenas insere isolada.
    def inserir_sangria(self, sangria: SangriaCaixa, caixa_id: int) -> dict | None:

        if not Validator().validar_negativos([sangria.valor_sangria_centavos]):
            return error(status=400, error=True, msg="Informe valores acima 0 (Teste)")

        # Valida se o caixa está fechado e busca o caixa
        dados_caixa: dict | None = ValidatorCaixa().validar_status_fechamento(caixa_id)

        if temErros(dados_caixa): 
            return dados_caixa

        if sangria.valor_sangria_centavos > dados_caixa['valor_gaveta_centavos']:
            return error(status=400, error=True, msg="""
                O valor da sangria e maior que o saldo do caixa,
                informe um valor que seja possível de realizar a 
                sangria.
            """)

        return self.sangria_repository.inserir_sangria(sangria)

    def listar_sangria(self) -> dict | list:

        sangrias: list = self.sangria_repository.listar_sangrias()

        if not sangrias:
            return error(status=200, error=False, msg="Não a sangrias feitas no momento")

        return {
            "qtd_sangrias_feitas": len(sangrias),
            "sangrias": sangrias
        }

    def total_sangrias_feitas(self, caixa_id: int) -> dict | None:

        dados_caixa: dict | None = ValidatorCaixa().validar_status_fechamento(caixa_id)

        if temErros(dados_caixa): 
            return dados_caixa

        total: dict = self.sangria_repository.total_sagrias_feitas(caixa_id)
        
        return {
            "registro_caixa": total['caixa_id'],
            "valor_total_sangrias": total['valor_total_sangrias']
        }


    def buscar_sangria_id(self, sangria_id: int) -> dict:

        sangria = self.sangria_repository.buscar_sangria_id(sangria_id)

        if sangria is None:
            return error(status=404, error=True, msg="Sangria não encontrada")
        return sangria

    


    