from src.models.caixa.caixa import Caixa

from src.funcs.erros_retornados import error

from src.repository.caixa_repository import CaixaRepository

from src.validator.validator import Validator

"Refator classe e funcionalidades"

class CaixaService:

    def __init__(self):
        self.caixa_repository = CaixaRepository()
    
    def cadastrar_caixa(self, caixa: Caixa) -> dict:

        if not Validator().validar_campos([
            caixa.nome,
            caixa.valor_gaveta_centavos,
        ]):
            return error(status=400, error=True, msg="Preeche os campos vazios")

        if not Validator().validar_negativos([caixa.valor_gaveta_centavos]):
            return error(status=400, error=True, msg="Valores negativos não são permitidos")

        return self.caixa_repository.cadastrar_caixa(caixa)