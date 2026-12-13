from src.database.connections import ConnectionDataBase

from src.models.caixa.caixa import Caixa

from src.enums.status_caixa import StatusCaixa

from src.decorators.errors import verificar_erros_banco

from src.funcs.erros_retornados import error

import sqlite3 as sql

"Refator classe e funcionalidades"

class CaixaRepository:

    @verificar_erros_banco
    def cadastrar_caixa(self, caixa: Caixa) -> dict:

        try:
            sql_query: str = """
                INSERT INTO caixas (
                    nome,
                    valor_gaveta_centavos,
                    status
                ) VALUES(?,?,?)
            """ 

            with ConnectionDataBase().connect_sql() as conn:

                cur = conn.execute(sql_query, (
                    caixa.nome,
                    caixa.valor_gaveta_centavos,
                    caixa.status.value
                ))

                return {
                    "sucesso": True,
                    "msg": "Caixa cadastrado com sucesso",
                    "caixa": {
                        "caixa_id": cur.lastrowid,
                        "nome": caixa.nome,
                        "valor_gaveta_centavos": caixa.valor_gaveta_centavos,
                        "status": caixa.status.value
                    }
                }
        except sql.IntegrityError:
            return error(status=400, error=True, msg="Caixa já está cadastrado")


        
