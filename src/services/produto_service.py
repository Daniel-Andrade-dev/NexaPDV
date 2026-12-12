# Módulos de Modelos e Enums
from src.models.produto.produto import Produto
from src.models.venda.venda import VendaIniciada
from src.enums.status_produto import StatusProduto

# Módulos de Repositórios
from src.repository.categoria_repository import CategoriaRepository
from src.repository.produto_repository import ProdutoRepository

# Módulos de Validação e Erros
from src.validator.validator import Validator
from src.validator.validator_types import ValidatorTypes
from src.funcs.erros_retornados import error, temErros

# Decorators
from src.decorators.time_func import medir_tempo_execucao

class ProdutoService:

    def __init__(self):
        self.produto_repository = ProdutoRepository()
        self.categoria_repository = CategoriaRepository()
        self.validor_type = ValidatorTypes()

    @medir_tempo_execucao
    def cadastrar_produto(self, categoria_id: int, produto: Produto) -> dict | int:

        if not Validator.validar_campos([
            produto.nome_produto,
            produto.preco_unitario_centavos,
            produto.estoque,
            produto.status
        ]):
            return error(status=400, error=True, msg="Preeche os campos que estão vazios")
        
        if not Validator.validar_negativos([produto.preco_unitario_centavos, produto.estoque]):
            return error(status=400,  error=True, msg="Informe valores acima de 0.")
        
        if produto.status not in [status.value for status in StatusProduto]:
            return error(status=400,  error=True, msg="Status inválido. Apenas (ativo ou inativo)")

        categoria = categoria_id if categoria_id != 0 else None
        
        return self.produto_repository.inserir_produto(categoria, produto)
    
    def atualizar_produto(self, categoria_id: int, produto: Produto) -> dict | int:

        dados_produto = self.produto_repository.buscar_produto(produto.codigo_produto)
        validator = self.validor_type.validar_valores_int(produto.preco_unitario_centavos)

        for resultado in (dados_produto, validator):
            if temErros(resultado): 
                return resultado
        
        if not Validator.validar_campos([
            produto.nome_produto,
            produto.preco_unitario_centavos,
            produto.estoque,
            produto.status
        ]):
            return error(status=400, error=True, msg="Preeche os campos que estão vazios")
        
        if not Validator.validar_negativos([produto.preco_unitario_centavos, produto.estoque]):
            return error(status=400,  error=True, msg="Informe valores acima de 0.")
        
        if produto.status not in [status.value for status in StatusProduto]: 
            return error(status=400,  error=True, msg="Status inválido. Apenas (ativo ou inativo)")
        
        categoria = categoria_id if categoria_id != 0 else None
        
        return self.produto_repository.atualizar_produto(categoria, produto)

    def deletar_produto(self, codigo_produto: int) -> dict | bool:
        dados_produto = self.buscar_produto(codigo_produto)

        if temErros(dados_produto): return dados_produto
        
        return self.produto_repository.deletar_produto(dados_produto['codigo_produto'])

    def retorno_estoque(self, codigo_produto: int, venda_inicida: VendaIniciada) -> dict:
        dados_produto = self.produto_repository.buscar_produto(codigo_produto)
        quantidade_retornada = int(dados_produto['estoque']) + venda_inicida.quantidade_venda
        
        return self.produto_repository.retorno_estoque(codigo_produto, quantidade_retornada)
    
    def baixa_estoque(self, codigo_produto: int, venda_iniciada: VendaIniciada) -> dict:
        dados_produto = self.produto_repository.buscar_produto(codigo_produto)
        novo_estoque = int(dados_produto['estoque']) - venda_iniciada.quantidade_venda

        if venda_iniciada.quantidade_venda > dados_produto['estoque'] or dados_produto['estoque'] <= 0:
            return error(status=400, error=True, msg=f"Não há estoque do produto {codigo_produto}")

        return self.produto_repository.baixa_estoque(dados_produto['codigo_produto'], novo_estoque)

    @medir_tempo_execucao
    def buscar_produto(self, codigo_produto: int) -> dict:
        dados_produto = self.produto_repository.buscar_produto(codigo_produto)

        if dados_produto is None:
            return error(status=404, error=True, msg="Produto não encontrado")

        return dados_produto