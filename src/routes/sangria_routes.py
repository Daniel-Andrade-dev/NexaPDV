from flask import Blueprint, jsonify, request

from src.services.sangria_service import SangriaCaixaService

from src.models.caixa.sangria_caixa import SangriaCaixa

from src.decorators.errors import verificar_erros_servidor

from datetime import datetime


sangria_bp = Blueprint("sangria", __name__)
sangria_service = SangriaCaixaService()

@sangria_bp.post("/caixas/sangria/<int:caixa_id>")
@verificar_erros_servidor
def inserir_sangria(caixa_id: int) -> tuple:

    payload = request.get_json()

    if not payload:
        return jsonify({"status": 400, "error": True, "msg": "Corpo da requisição inválida"}), 400


    sangria_caixa = SangriaCaixa(
        sangria_id=None,
        caixa_id=caixa_id,
        valor_sangria_centavos=payload['valor_sangria_centavos'],
        criada_em=datetime.now().strftime("%d-%m-%YT%H:%M")
    )

    resultado_service = sangria_service.inserir_sangria(sangria_caixa, caixa_id)

    return jsonify(resultado_service), resultado_service.get("status", 201)

@sangria_bp.get("/caixas/sangrias")
@verificar_erros_servidor
def listar_sangrias() -> tuple:
    return jsonify(sangria_service.listar_sangria()), 200

@sangria_bp.get("/caixas/sangrias/total/<int:caixa_id>")
@verificar_erros_servidor
def total_sangrias_feitas(caixa_id: int) -> tuple:
    resultado_service = sangria_service.total_sangrias_feitas(caixa_id)
    return jsonify(resultado_service), resultado_service.get("status", 200)

@sangria_bp.get("/caixas/sangria/<int:sangria_id>")
@verificar_erros_servidor
def buscar_sangria_id(sangria_id) -> tuple:
    resultado_service = sangria_service.buscar_sangria_id(sangria_id)
    return jsonify(resultado_service), resultado_service.get("status", 200)