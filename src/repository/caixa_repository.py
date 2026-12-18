from src.database.connections import ConnectionDataBase

from src.models.caixa.caixa import Caixa

from src.enums.status_caixa import StatusCaixa

from src.decorators.errors import verificar_erros_banco

from src.funcs.erros_retornados import error

import sqlite3 as sql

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

    @verificar_erros_banco
    def abertura_caixa(self, caixa: Caixa, valor_adicionado: int) -> dict:

        sql_query = """
            UPDATE
                caixas
            SET 
                valor_gaveta_centavos = ?,
                status = ?
            WHERE
                caixa_id = ? 
        """ 

        with ConnectionDataBase().connect_sql() as conn:
            cur = conn.execute(sql_query, (
                valor_adicionado,
                StatusCaixa.LIVRE,
                caixa.caixa_id
            ))

            return {
                "sucesso": cur.rowcount > 0,
                "msg": f"Caixa {caixa.nome} está livre"
            }

    @verificar_erros_banco
    def buscar_caixa_id(self, caixa_id: int) -> dict | None: 

        sql_query = """
            SELECT
                caixa_id,
                nome,
                valor_gaveta_centavos,
                status
            FROM
                caixas
            WHERE
                caixa_id = ? 
        """

        with ConnectionDataBase().connect_sql() as conn:
            cur = conn.execute(sql_query, (caixa_id,))
            caixa = cur.fetchone()

            return dict(caixa) if caixa is not None else None


    @verificar_erros_banco
    def reforco_caixa(self, caixa_id: int, valor_reforco_centavos: int) -> dict:

        sql_query = """
            UPDATE
                caixas
            SET
                valor_gaveta_centavos = ? 
            WHERE
                caixa_id = ? 
        """

        with ConnectionDataBase().connect_sql() as conn:
            cur = conn.execute(sql_query, (valor_reforco_centavos, caixa_id))

            return {
                "sucesso": cur.rowcount > 0,
                "msg": f"Valor de reforço inserido no caixa {caixa_id}"
            }