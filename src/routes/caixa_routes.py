from flask import jsonify, request, Blueprint

from src.models.caixa.caixa import Caixa

from src.services.caixa_service import CaixaService
from src.services.pagamentos_service import PagamentoService

from src.decorators.errors  import verificar_erros_servidor

from src.funcs.erros_retornados import temErros


caixa_bp = Blueprint("caixa", __name__)
caixa_service = CaixaService()
pagamento_service = PagamentoService()

@caixa_bp.post("/caixas/cadastro")
@verificar_erros_servidor
def cadastrar_caixa() -> tuple:

    payload = request.get_json()

    if not payload:
        return jsonify({"status": 400, "error": True, "msg": "Corpo da requisição inválida"}), 400

    caixa = Caixa(
        caixa_id=None,
        nome=payload['nome'],
        valor_gaveta_centavos=0,
    )
    
    resultado_service = caixa_service.cadastrar_caixa(caixa)

    return jsonify(resultado_service), resultado_service.get("status", 201)


@caixa_bp.put("/caixas/abertura/<int:caixa_id>")
@verificar_erros_servidor
def abertura_caixa(caixa_id: int) -> tuple:
    payload = request.get_json()

    if not payload:
        return jsonify({"status": 400, "error": True, "msg": "Corpo da requisição inválida"}), 400
    
    resultado_service = caixa_service.abertura_caixa(caixa_id, payload['valor_gaveta_centavos'])
    
    return jsonify(resultado_service), resultado_service.get("status", 200)

@caixa_bp.get("/caixas/<int:caixa_id>")
@verificar_erros_servidor
def buscar_caixa_id(caixa_id: int) -> tuple:

    resultado_service = caixa_service.buscar_caixa_id(caixa_id)

    if temErros(resultado_service): 
        return jsonify(resultado_service), resultado_service.get("status", 200)

    return jsonify(resultado_service), 200


@caixa_bp.get("/caixas/pagamentos/<int:caixa_id>")
@verificar_erros_servidor
def total_pagamentos_feito(caixa_id):
    return jsonify(pagamento_service.total_pagamentos_feitos(caixa_id)), 200


@caixa_bp.post("/caixas/reforco/<int:caixa_id>")
@verificar_erros_servidor
def reforco_caixa(caixa_id: int):

    payload = request.get_json()

    if not payload:
        return jsonify({"status": 400, "error": True, "msg": "Corpo da requisição inválida"}), 400

    resultado_service = caixa_service.reforco_caixa(caixa_id, payload['valor_reforco_centavos'])

    return jsonify(resultado_service), resultado_service.get("status", 201)