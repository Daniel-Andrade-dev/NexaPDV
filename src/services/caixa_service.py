from src.models.caixa.caixa import Caixa

from src.funcs.erros_retornados import error, temErros

from src.repository.caixa_repository import CaixaRepository

from src.validator.validator import Validator, ValidatorCaixa


class CaixaService:

    def __init__(self):
        self.caixa_repository = CaixaRepository()
        self.validator_caixa = ValidatorCaixa()

    def cadastrar_caixa(self, caixa: Caixa) -> dict:

        if not Validator().validar_campos([caixa.nome]):
            return error(status=400, error=True, msg="Preeche os campos vazios")

        return self.caixa_repository.cadastrar_caixa(caixa)

    def abertura_caixa(self, caixa_id: int, valor_adicionado_centavos: int) -> dict | None:

        if not Validator().validar_negativos([valor_adicionado_centavos]):
            return error(status=400, error=True, msg="Informe valores acima de 0")
        
        caixa_validado = self.validator_caixa.validar_status_abertura(caixa_id)

        if temErros(caixa_validado): 
            return caixa_validado

        caixa = Caixa.from_dict(caixa_validado, caixa_id)
        valor_adicionado = caixa.valor_gaveta_centavos + valor_adicionado_centavos

        return self.caixa_repository.abertura_caixa(caixa, valor_adicionado)

    def buscar_caixa_id(self, caixa_id: int) -> dict:
        dados_caixa = self.caixa_repository.buscar_caixa_id(caixa_id)

        if dados_caixa is None:
            return error(status=404, error=True, msg="Caixa não encontrado")

        return dados_caixa

    def reforco_caixa(self, caixa_id: int, valor_reforco_centavos: int) -> dict | None:

        if not Validator().validar_negativos([valor_reforco_centavos]):
            return error(status=400, error=True, msg="Informe valores acima de 0")
        
        caixa_validado = self.validator_caixa.validar_status_fechamento(caixa_id)

        if temErros(caixa_validado):
            return caixa_validado

        reforco = caixa_validado['valor_gaveta_centavos'] + valor_reforco_centavos

        return self.caixa_repository.reforco_caixa(caixa_validado['caixa_id'], reforco)