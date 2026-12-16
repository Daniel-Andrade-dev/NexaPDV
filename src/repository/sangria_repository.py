from src.models.caixa.sangria_caixa import SangriaCaixa

from src.decorators.errors import verificar_erros_banco

from src.database.connections import ConnectionDataBase


class SangriaCaixaRepository:

    @verificar_erros_banco
    def inserir_sangria(self, sangria: SangriaCaixa) -> dict:

        sql_query = """
            INSERT INTO sangrias (
                caixa_id,
                valor_sangria_centavos,
                criada_em
            ) VALUES (?,?,?)
        """

        with ConnectionDataBase().connect_sql() as conn:

            cur = conn.execute(sql_query, (
                sangria.caixa_id,
                sangria.valor_sangria_centavos,
                sangria.criada_em
            ))

            return {
                "sucesso": True, 
                "msg": "Sangria realizada com sucesso",
                "sangria": {
                    "sangria_id": cur.lastrowid,
                    "caixa_id": sangria.caixa_id,
                    "valor_sangria_centavos": sangria.valor_sangria_centavos,
                    "criada_em": sangria.criada_em
                }
            }

    @verificar_erros_banco
    def listar_sangrias(self) -> list:

        sql_query = """
            SELECT
                sangria_id,
                caixa_id,
                valor_sangria_centavos,
                criada_em
            FROM
                sangrias
        """

        with ConnectionDataBase().connect_sql() as conn:

            cur = conn.execute(sql_query)
            sangrias = cur.fetchall()

            return [dict(sangria) for sangria in sangrias]

    @verificar_erros_banco
    def total_sagrias_feitas(self, caixa_id: int) -> dict:

        # Caso retorno null, ao invés de retorna null retorna 0
        sql_query = """
            SELECT
                caixa_id,
                COALESCE(SUM(valor_sangria_centavos),0) AS valor_total_sangrias
            FROM
                sangrias
            WHERE 
                caixa_id = ? 
        """

        with ConnectionDataBase().connect_sql() as conn:

            cur = conn.execute(sql_query, (caixa_id,))
            valor_total_sangrias = cur.fetchone()

            return dict(valor_total_sangrias)

    @verificar_erros_banco
    def buscar_sangria_id(self, sangria_id: int) -> dict | None:

        sql_query = """
            SELECT
                sangria_id,
                caixa_id,
                valor_sangria_centavos,
                criada_em
            FROM 
                sangrias
            WHERE 
                sangria_id = ? 
        """


        with ConnectionDataBase().connect_sql() as conn:

            cur = conn.execute(sql_query, (sangria_id,))
            sangria = cur.fetchone()

            return dict(sangria) if sangria is not None else None