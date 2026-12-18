from flask import Flask
from flask_cors import CORS

from src.routes.caixa_routes import caixa_bp
from src.routes.categoria_routes import categoria_bp
from src.routes.produto_routes import produto_bp
from src.routes.venda_routes import venda_bp
from src.routes.relatorio_venda_routes import relatorio_venda_bp
from src.routes.relatorio_produto_routes import relatorio_produto_bp
from src.routes.sangria_routes import sangria_bp
from src.routes.fechamento_caixa_routes import fechamento_caixa_bp

BLUEPRINTS = [
    caixa_bp,
    categoria_bp,
    produto_bp,
    venda_bp,
    relatorio_produto_bp,
    relatorio_venda_bp,
    sangria_bp,
    fechamento_caixa_bp
]

def create_app() -> Flask:
    app = Flask(__name__)
    app.json.sort_keys = False
    CORS(app)
    
    for blueprint in BLUEPRINTS:
        app.register_blueprint(blueprint)

    return app


app = create_app()

if __name__ == "__main__":
    app.run(
        debug=True
    )
