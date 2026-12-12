from src.models.categoria.categoria import Categoria
from src.repository.categoria_repository import CategoriaRepository
from src.validator.validator import Validator
from src.enums.status_categoria import StatusCategoria
from src.funcs.erros_retornados import temErros, error

class CategoriaService:

    def __init__(self):
        self.categoria_repository = CategoriaRepository()

    def adicionar_categoria(self, categoria: Categoria) -> dict:

        if not Validator.validar_campos([categoria.status]):
            return error(status=400, error=True, msg="Preeche os campos para cadastrar")
               
        if categoria.status not in [status.value for status in StatusCategoria]:
            return error(status=400, error=True, msg="Status inválido. Apenas (ativa ou inativa)")
        
        return self.categoria_repository.adicionar_categoria(categoria)

    def atualizar_categoria(self, categoria: Categoria) -> dict:  
        resultado_busca = self.buscar_categoria_id(categoria.categoria_id)

        if temErros(resultado_busca):
            return resultado_busca
    
        if not Validator.validar_campos([categoria.status]):
            return error(status=400, error=True, msg="Há campos vazios para serem preenchidos")
                
        if categoria.status not in [status.value for status in StatusCategoria]:
            return error(status=400, error=True, msg="Status inválido. Apenas (ativa ou inativa)")
        
        return self.categoria_repository.atualizar_categoria(categoria)

    def categorias_cadastradas(self) -> list[dict] | dict:
        return self.categoria_repository.listar_categorias()

    def buscar_categoria_id(self, categoria_id: int) -> dict | None:
        dados_categoria = self.categoria_repository.buscar_categoria_id(categoria_id)

        if dados_categoria is None: 
            return error(status=404, error=True, msg="Categoria não encontrada")
        
        return dados_categoria
 
    def deletar_categoria(self, categoria_id: int) -> dict | bool:
        resultado_busca = self.buscar_categoria_id(categoria_id)

        if temErros(resultado_busca):
            return resultado_busca

        categoria = Categoria(
            categoria_id=resultado_busca['categoria_id'],
            nome=resultado_busca['nome'],
            status=resultado_busca['status']
        )

        return self.categoria_repository.deletar_categoria(categoria)

