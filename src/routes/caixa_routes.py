from flask import jsonify, request, Blueprint

from src.models.caixa.caixa import Caixa
from src.services.caixa_service import CaixaService
from src.decorators.errors  import verificar_erros_servidor

caixa_bp = Blueprint("caixa", __name__)
caixa_service = CaixaService()

@caixa_bp.post("/caixas/cadastro")
@verificar_erros_servidor
def cadastrar_caixa() -> tuple:

    payload = request.get_json()

    if not payload:
        return jsonify({"status": 400, "error": True, "msg": "Corpo da requisição inválida"}), 400

    caixa = Caixa(
        caixa_id=None,
        nome=payload['nome'],
        valor_gaveta_centavos=payload['valor_gaveta_centavos'],
    )
    
    resultado_service = caixa_service.cadastrar_caixa(caixa)

    return jsonify(resultado_service), resultado_service.get("status", 201)

