from flask import jsonify, request, Blueprint

from src.services.fechamento_caixa_service import FechamentoCaixaService

from src.decorators.errors import verificar_erros_servidor


fechamento_caixa_bp = Blueprint("fechamento_caixa", __name__)
fechamento_caixa_service = FechamentoCaixaService()


@fechamento_caixa_bp.post("/caixas/fechamento/<int:caixa_id>")
@verificar_erros_servidor
def fechamento_caixa(caixa_id: int):

    payload = request.get_json()

    if not payload:
        return jsonify({"status": 400, "error": True, "msg": "Corpo da requisição inválida"}), 400

    dados = {
        "caixa_id": caixa_id,
        "valor_contado_centavos": payload['valor_contado_centavos']
    }

    resultado_service = fechamento_caixa_service.fechamento_caixa(dados)

    return jsonify(resultado_service), resultado_service.get("status", 201)

