from flask import jsonify, request, Blueprint

from src.services.produto_service import ProdutoService
from src.models.produto.produto import Produto
from src.services.categoria_service import CategoriaService
from src.decorators.errors import verificar_erros_servidor

produto_bp = Blueprint("produto", __name__)
produto_service = ProdutoService()
categoria_service = CategoriaService()

@produto_bp.post("/produtos")
@verificar_erros_servidor
def cadastrar_produto():
    payload = request.get_json()

    if not payload:
        return jsonify({"status": 400, "error": True, "msg": "Corpo da requisição inválida"}), 400

    produto = Produto(
        codigo_produto=None,
        categoria_id=payload['categoria_id'],
        nome_produto=payload['nome_produto'],
        preco_unitario_centavos=payload['preco_unitario_centavos'],
        estoque=payload['estoque'],
        status=payload['status'] 
    )

    resultado_service = produto_service.cadastrar_produto(payload['categoria_id'],produto)

    return jsonify(resultado_service), resultado_service.get("status", 201)


@produto_bp.get("/produtos/<int:codigo_produto>")
@verificar_erros_servidor
def buscar_produto(codigo_produto: int):
    resultado_service = produto_service.buscar_produto(codigo_produto)

    if "error" in resultado_service:
        return jsonify(resultado_service), resultado_service.get("status", 404)
    return jsonify(resultado_service), 200


@produto_bp.delete("/produtos/<int:codigo_produto>")
@verificar_erros_servidor
def deletar_produto(codigo_produto: int):
    resultado_service = produto_service.deletar_produto(codigo_produto)

    if "error" in resultado_service:
        return jsonify(resultado_service), resultado_service.get("status", 404)
    return jsonify(resultado_service), 200

@produto_bp.put("/produtos/<int:codigo_produto>")
@verificar_erros_servidor
def atualizar_produto(codigo_produto: int):
    payload = request.get_json()

    if not payload:
        return jsonify({"status": 400, "error": True, "msg": "Corpo da requisição inválida"}), 400
    
    produto = Produto(
        codigo_produto=codigo_produto,
        categoria_id=payload['categoria_id'],
        nome_produto=payload['nome_produto'],
        preco_unitario_centavos=payload['preco_unitario_centavos'],
        estoque=payload['estoque'],
        status=payload['status']
    )

    resultado_service = produto_service.atualizar_produto(payload['categoria_id'], produto)

    if "error" in resultado_service:
        return jsonify(resultado_service), resultado_service.get("status", 400)
    return jsonify(resultado_service), 200
