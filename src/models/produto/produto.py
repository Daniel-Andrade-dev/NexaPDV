from dataclasses import dataclass
from src.enums.status_produto import StatusProduto

@dataclass
class Produto:
    codigo_produto: int 
    categoria_id: int
    nome_produto: str 
    preco_unitario_centavos: int 
    estoque: int 
    status: StatusProduto = StatusProduto.ATIVO

    @classmethod
    def from_dict(cls, dados: dict) -> Produto:
        return cls(
            codigo_produto=dados['codigo_produto'],
            categoria_id=dados['categoria_id'],
            nome_produto=dados['nome_produto'],
            preco_unitario_centavos=dados['preco_unitario_centavos'],
            estoque=dados['estoque'],
            status=dados['status']
        )