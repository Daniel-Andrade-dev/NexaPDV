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
    def from_dict(cls, dados: dict, codigo_produto: int) -> Produto:
        return cls(
            codigo_produto=dados.get("codigo_produto", codigo_produto),
            categoria_id=dados.get("categoria_id", None),
            nome_produto=dados.get("nome_produto", None),
            preco_unitario_centavos=dados.get("preco_unitario_centavos", 0),
            estoque=dados.get("estoque", 0),
            status=dados.get("status", StatusProduto.ATIVO)
        )