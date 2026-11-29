from src.enums.status_caixa import StatusCaixa
from src.enums.status_venda import StatusVenda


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
        buscar_venda_iniciada = self.relatorio_venda_iniciada.buscar_vendas_iniciadas(venda_iniciada_id)

        if buscar_venda_iniciada['status'] == StatusVenda.CONCLUIDA: return {
            "status": 400,
            "erro": "Venda já está concluída, faça outra venda que esteja aberta"
        }
            
        if buscar_venda_iniciada['status'] == StatusVenda.CANCELADA: return {
            "status": 400,
            "erro": "Venda está cancelada, faça outra venda que esteja aberta"
        }

        return {"venda_iniciada": buscar_venda_iniciada}

    def validar_status_venda_cancelada(self, venda_iniciada_id: int):
        buscar_venda_iniciada = self.relatorio_venda_iniciada.buscar_vendas_iniciadas(venda_iniciada_id)

        if buscar_venda_iniciada['status'] == StatusVenda.CONCLUIDA: return {
            "status": 400,
            "erro": "Não é possível cancelar vendas concluídas"
        }

        if buscar_venda_iniciada['status'] == StatusVenda.CANCELADA: return {
            "status": 400,
            "erro": "A venda iniciada já está cancelada"
        }

        return {"venda_iniciada": buscar_venda_iniciada}

class ValidatorCaixa:

    def __init__(self):
        from src.repository.caixa_repository import CaixaRepository

        self.caixa_repository = CaixaRepository()

    def retorno(self, caixa) -> dict:
        return {"caixa": caixa}

    def validar_busca(self, caixa_id) -> dict:
        caixa = self.caixa_repository.buscar_caixa_id(caixa_id)

        return {
            "status": 404,
            "erro": "Caixa não encontrado"
        } if caixa is None else self.retorno(caixa)
    
    def validar_status_abertura_caixa(self, caixa_id: int) -> dict | None:
        caixa_buscado = self.validar_busca(caixa_id)

        if "erro" in caixa_buscado: return caixa_buscado

        if caixa_buscado['caixa']['status'] == StatusCaixa.ABERTO: return {   
            "status": 400,
            "erro": f"O caixa {caixa_buscado['caixa']['caixa_id']} já está aberto"
        }

        return caixa_buscado


    def validar_status_fechamento_caixa(self, caixa_id: int) -> dict:
        caixa_buscado = self.validar_busca(caixa_id)

        if "erro" in caixa_buscado: return caixa_buscado

        if caixa_buscado['caixa']['status'] == StatusCaixa.FECHADO: return {
            "status": 400,
            "erro": f"Caixa {caixa_buscado['caixa']['caixa_id']} está fechado"
        }

        return caixa_buscado