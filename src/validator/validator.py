from src.enums.status_caixa import StatusCaixa
from src.enums.status_venda import StatusVenda
from src.funcs.erros_retornados import error

class Validator:

    @staticmethod
    def validar_negativos(valores: list) -> bool:
        return all(v > 0 for v in valores)

    @staticmethod
    def validar_campos(valores: list) -> bool:
        return all(
            valor is not None and str(valor).strip() != ""
            for valor in valores
        )


class ValidatorVenda:

    def __init__(self):
        from src.services.relatorios_service.relatorio_venda_service import RelatorioVendasService

        self.relatorio_venda_iniciada = RelatorioVendasService()

    def validar_status(self, venda_iniciada_id: int):
        dados_venda = self.relatorio_venda_iniciada.buscar_vendas_iniciadas(venda_iniciada_id)

        if dados_venda['status'] == StatusVenda.CONCLUIDA: 
            return error(status=400, error=True, msg="Venda já está concluída, faça outra venda que esteja aberta")
            
        if dados_venda['status'] == StatusVenda.CANCELADA: 
            return error(status=400, error=True, msg="Venda está cancelada, faça outra venda que esteja aberta")
  
        return dados_venda

    def validar_status_venda_cancelada(self, venda_iniciada_id: int):
        dados_venda = self.relatorio_venda_iniciada.buscar_vendas_iniciadas(venda_iniciada_id)
    
        if dados_venda['status'] == StatusVenda.CONCLUIDA: 
            return error(status=400, error=True, msg="Venda está cancelada não e possível concluir")

        if dados_venda['status'] == StatusVenda.CANCELADA: 
            return error(status=400, error=True, msg="A venda iniciada já está cancelada")

        return dados_venda

# REFATORAR
class ValidatorCaixa:

    def __init__(self):
        from src.repository.caixa_repository import CaixaRepository

        self.caixa_repository = CaixaRepository()

    def validar_busca(self, caixa_id) -> dict:
        dados_caixa = self.caixa_repository.buscar_caixa_id(caixa_id)

        if dados_caixa is None: return error(
            status=404,
            error=True,
            msg="Caixa não encontrado"
        )
        
        return dados_caixa
    
    def validar_status_abertura_caixa(self, caixa_id: int) -> dict | None:
        caixa_buscado = self.validar_busca(caixa_id)

        if caixa_buscado['status'] == StatusCaixa.ABERTO:             
            return error(status=400, error=True, msg=f'Caixa {caixa_buscado['caixa_id']} está aberto')

        return caixa_buscado

    def validar_status_fechamento_caixa(self, caixa_id: int) -> dict:
        caixa_buscado = self.validar_busca(caixa_id)
        
        if caixa_buscado['status'] == StatusCaixa.FECHADO:
            return error(status=400, error=True, msg=f'Caixa {caixa_buscado['caixa_id']} está fechado')

        return caixa_buscado