# Bibliotecas Nativas
from datetime import datetime
import base64
import io

# Bibliotecas de Terceiros
import qrcode

# Módulos de Modelos
from src.models.caixa.caixa import Caixa
from src.models.produto.produto import Produto
from src.models.venda.venda import VendaFinalizada, VendaIniciada
from src.models.pagamentos.pagamentos import Pagamento

# Enums
from src.enums.forma_pagamento import FormaPagamentos
from src.enums.status_produto import StatusProduto

# Serviços
from src.services.caixa_service import CaixaService
from src.services.carrinho import Carrinho
from src.services.produto_service import ProdutoService
from src.services.relatorios_service.relatorio_venda_service import RelatorioVendasService
from src.services.pagamentos_service import PagamentoService

# Classes Utilitárias e de Formatação
from src.classes.comprovante import Comprovante
from src.classes.desconto import Desconto
from src.classes.pagamento_invalido import PagamentoInvalido
from src.classes.response_format import CarrinhoResponseFormat, VendaResponseFormat

# Repositórios
from src.repository.venda_repository import VendaRepository

# Decorators, Validadores e Funções de Erro
from src.decorators.time_func import medir_tempo_execucao
from src.funcs.erros_retornados import error, temErros
from src.validator.validator import Validator, ValidatorCaixa, ValidatorVenda



class VendaService:
 
    def __init__(self) -> None:
        self.venda_repository = VendaRepository()
        self.relatorio_venda_service = RelatorioVendasService()
        self.produto_service = ProdutoService()
        self.caixa_service = CaixaService()
        self.comprovante = Comprovante()

    def calcular_troco_e_verificar(self, valor_total_centavos: int, valor_dinheiro_centavos: int) -> dict | int:

        if not Validator().validar_negativos([valor_dinheiro_centavos]):
            return error(status=400, error=True, msg="Informe valores acima de 0.")

        if valor_dinheiro_centavos < valor_total_centavos:
            return error(status=400, error=True, msg=f"Valor insuficiente faltam: {valor_total_centavos - valor_dinheiro_centavos:.2f}")
        
        if valor_dinheiro_centavos == valor_total_centavos: return 0

        return valor_dinheiro_centavos - valor_total_centavos

    @medir_tempo_execucao
    def iniciar_venda(self, itens_vendas: list[dict], caixa_id: int) -> dict | None | list:

        caixa_validado = ValidatorCaixa().validar_status_fechamento(caixa_id)

        carrinho_obj = Carrinho() 
        verificar_carrinho = carrinho_obj.verificar_carrinho(itens_vendas)
        
        if temErros(caixa_validado): return caixa_validado
        if temErros(verificar_carrinho): return verificar_carrinho

        for item in itens_vendas:

            dados_produto = self.produto_service.buscar_produto(
                item["codigo_produto"]
            )

            if temErros(dados_produto): return dados_produto

            if dados_produto['status'] == StatusProduto.INATIVO:
                return error(status=400, error=True, msg=f"Produto {dados_produto['codigo_produto']} está inativo")
            
            baixa_estoque = self.produto_service.baixa_estoque(
                dados_produto['codigo_produto'], 
                item['venda_obj']
            )

            if temErros(baixa_estoque): return baixa_estoque

            produto = Produto.from_dict(dados_produto, dados_produto['codigo_produto'])
            carrinho_obj.adicionar_ao_carrinho(item['venda_obj'], produto)
            
        subtotal_centavos = carrinho_obj.obter_valor_total_carrinho()
        # Desconto de 15% se o valor total for maior ou igual a 150.00
        desconto_centavos = Desconto.aplicar_desconto(subtotal_centavos)
        valor_total_centavos = subtotal_centavos - desconto_centavos

        resultado_repository = self.venda_repository.inserir_venda_iniciada(
            carrinho_obj.itens,
            desconto_centavos,
            subtotal_centavos,
            valor_total_centavos
        ) 

        if temErros(resultado_repository): 
            return resultado_repository


        # Alguns dados do pagamentos retornara null, pois o pagamento e gravado como pendente
        # e não pago Ex.: Venda Iniciada -> Pagamento pendente -> Venda Finalizada -> Pagamento Pago
        pagamento = Pagamento(
            pagamento_id=None,
            caixa_id=caixa_validado['caixa_id'],
            venda_finalizada_id=None,
            forma_pagamento=None,
            valor_total_centavos=valor_total_centavos,
            valor_pago_centavos=None,
            feito_em=None
        )

        resultado_pagamento = PagamentoService().inserir_pagamentos(pagamento)

        if temErros(resultado_pagamento): 
            return resultado_pagamento
        
        response_carrinho = CarrinhoResponseFormat.response_api_carrinho(carrinho_obj.itens)
        response = []  
        
        self.venda_repository.inserir_itens_venda(carrinho_obj.itens, resultado_repository['venda_iniciada_id'])
        carrinho_obj.limpar_carrinho()
      
        response.append({
            "sucesso": True,
            "carrinho": response_carrinho,
            "venda": resultado_repository,
            "pagamento": resultado_pagamento
        })

        return VendaResponseFormat.response_api_venda_iniciada(response)

    @medir_tempo_execucao
    def cancelar_venda(self, pagamento_id: int, venda_iniciada_id: int) -> dict:

        dados_venda = ValidatorVenda().validar_status_venda_cancelada(venda_iniciada_id)
        itens = self.venda_repository.buscar_itens_venda(venda_iniciada_id)

        if temErros(dados_venda): return dados_venda    
        
        if not itens: 
            return error(status=404, error=True, msg=f"Não a itens na venda ID {dados_venda['venda_iniciada_id']}")

        venda_iniciada = VendaIniciada.from_dict(dados_venda, venda_iniciada_id)

        response_produto = []
        for item in itens:
            response = self.produto_service.retorno_estoque(
                item['codigo_produto'],
                venda_iniciada
            )

            response_produto.append(response)

        resultado_cancelamento_pagamento = PagamentoService().cancelamento_pagamento(pagamento_id)
        resultado_cancelamento_venda = self.venda_repository.cancelar_venda(dados_venda['venda_iniciada_id'])
        
        return {
            "venda_cancelada": resultado_cancelamento_venda,
            "pagamento_cancelado": resultado_cancelamento_pagamento,
            "resultado_produto": response_produto
        }

    @medir_tempo_execucao
    def finalizar_venda(self, caixa_id: int, venda_finalizada: VendaFinalizada, venda_iniciada_id: int, pagamento_id: int, valor_dinheiro: int = 0) -> dict | None:

        dados_venda = ValidatorVenda().validar_status(venda_iniciada_id)
        caixa_validado = ValidatorCaixa().validar_status_fechamento(caixa_id)
        pagamento_buscado = PagamentoService().buscar_pagamento_id(pagamento_id)
        itens = self.venda_repository.buscar_itens_venda(venda_iniciada_id)
        forma_pagamento_invalido = PagamentoInvalido().verificar_pagamento_invalido(venda_finalizada.forma_pagamento)

        response = []

        for resultado in (dados_venda, caixa_validado, pagamento_buscado, itens, forma_pagamento_invalido):
            if temErros(resultado):
                return resultado
        
        troco_centavos = 0
        if venda_finalizada.forma_pagamento == FormaPagamentos.DINHEIRO:
                       
            troco_centavos = self.calcular_troco_e_verificar(
                dados_venda['valor_total_centavos'],
                valor_dinheiro
            )

        if temErros(troco_centavos): 
            return troco_centavos


        pagamento = Pagamento.from_dict(pagamento_buscado, pagamento_id)
        venda_iniciada = VendaIniciada.from_dict(dados_venda, venda_iniciada_id)

        resultado_repository = self.venda_repository.finalizar_venda(
            venda_finalizada=venda_finalizada,
            valor_total_centavos=dados_venda['valor_total_centavos'],
            troco_centavos=troco_centavos,
        )

        if temErros(resultado_repository): return resultado_repository

        status_venda_iniciada = self.venda_repository.atualizar_status_venda(venda_iniciada_id)
        resultado_pagamento = PagamentoService().atualizar_dados_pagamento(
            venda_finalizada_id=resultado_repository['venda_finalizada_id'],
            venda_finalizada=venda_finalizada,
            pagamento=pagamento
        )

        comprovante = self.comprovante.modelo_comprovante(
            itens=itens,
            troco_centavos=troco_centavos,
            subtotal_centavos=dados_venda['subtotal_centavos'],
            desconto_centavos=dados_venda['desconto_centavos'],
            venda_iniciada=venda_iniciada,
            valor_total_centavos=dados_venda['valor_total_centavos'],
            venda_finalizada=venda_finalizada
        )

        if temErros(comprovante): return comprovante

        response.append({
            "sucesso": True,
            "venda": resultado_repository,
            "msg_comprovante": self.comprovante.criar_arquivo_comprovante(venda_iniciada, comprovante),
            "status_venda_iniciada": status_venda_iniciada,
            "pagamento": resultado_pagamento
        })

        return VendaResponseFormat.response_api_venda_finalizada(response)

    @medir_tempo_execucao
    def gerar_qrcode(self) -> dict:
        img = qrcode.make("Pagamento feito com sucesso")

        buffer = io.BytesIO()
        img.save(buffer, format="PNG")
        
        img_base64 = base64.b64encode(buffer.getvalue()).decode("utf-8")
        
        return {"qrcode":img_base64}

    @medir_tempo_execucao
    def finalizar_venda_pix(self, caixa_id: int, venda_finalizada: VendaFinalizada, venda_iniciada_id: int) -> dict | None:

        dados_venda = self.validar_status.validar_status(venda_iniciada_id)
        caixa_validado = ValidatorCaixa().validar_status_fechamento(caixa_id)
        itens = self.venda_repository.buscar_itens_venda(venda_iniciada_id)
        forma_pagamento_invalido_pix = PagamentoInvalido().verificar_pagamento_pix_invalido(venda_finalizada.forma_pagamento)
        response = []

        for resultado in (dados_venda, caixa_validado, forma_pagamento_invalido_pix):
            if temErros(resultado): 
                return resultado

        troco_centavos = 0

       #caixa = Caixa.from_dict(caixa_validado, caixa_id)
        venda_iniciada = VendaIniciada.from_dict(dados_venda, venda_iniciada_id)

        resultado_repository = self.venda_repository.finalizar_venda(
            venda=venda_finalizada,
            valor_total_centavos=dados_venda['valor_total_centavos'],
            troco_centavos=troco_centavos,
            horario=datetime.now().strftime("%H:%M"),
            data=datetime.now().strftime("%Y-%m-%d")
        )

        if temErros(resultado_repository): return resultado_repository
        """
        pagamentos_caixa = PagamentosCaixa(
            pagamento_id=None,
            caixa_id=dados_caixa['caixa_id'],
            forma_pagamento=resultado_repository['pagamento']['forma'],
            valor_total_venda_centavos=dados_venda['valor_total_centavos'],
            valor_pago_centavos=resultado_repository['pagamento']['valor_pago_centavos']
        )
        """
        #registro_caixa = self.caixa_service.inserir_pagamentos_caixa(caixa, pagamentos_caixa, troco_centavos)
        status_venda_iniciada = self.venda_repository.atualizar_status_venda(venda_iniciada_id)

        comprovante = self.comprovante.modelo_comprovante(
            itens=itens,
            troco_centavos=troco_centavos,
            subtotal_centavos=dados_venda['subtotal_centavos'],
            desconto_centavos=dados_venda['desconto_centavos'],
            venda_iniciada=venda_iniciada,
            valor_total_centavos=dados_venda['valor_total_centavos'],
            venda_finalizada=venda_finalizada
        )

        if temErros(comprovante): return comprovante

        response.append({
            "sucesso": True,
            "venda": resultado_repository,
            "msg_comprovante": self.comprovante.criar_arquivo_comprovante(venda_iniciada, comprovante),
            "status_venda_iniciada": status_venda_iniciada,
            "resultado_pagamento_caixa": "EM REFATORAÇÃO"
        })

        return VendaResponseFormat.response_api_venda_finalizada(response)


    def comprovante_venda(self, venda_iniciada_id: int, pagamento_id: int):
        pass