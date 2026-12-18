
from src.database.connections import ConnectionDataBase

from src.models.caixa.fechamento_caixa import FechamentoCaixa

from src.decorators.errors import verificar_erros_banco

from src.enums.status_caixa import StatusCaixa

class FechamentoCaixaRepository:

    @verificar_erros_banco
    def fechamento_caixa(self, fechamento_caixa: FechamentoCaixa) -> dict:

        sql_query = """
            INSERT INTO fechamento_caixas (
                caixa_id,
                valor_contado_centavos,
                valor_esperado_centavos,
                diferenca_centavos,
                fechamento_em
            ) VALUES (?,?,?,?,?)
        """

        sql_query_caixa = """
            UPDATE
                caixas
            SET
                status = ? 
            WHERE
                caixa_id = ?
        """

        with ConnectionDataBase().connect_sql() as conn:

            cur = conn.execute(sql_query, (
                fechamento_caixa.caixa_id,
                fechamento_caixa.valor_contado_centavos,
                fechamento_caixa.valor_esperado_centavos,
                fechamento_caixa.diferenca_centavos,
                fechamento_caixa.fechamento_em
            ))

            conn.execute(sql_query_caixa, (StatusCaixa.FECHADO, fechamento_caixa.caixa_id))

            fechamento_id = cur.lastrowid

            return {
                "sucesso": True,
                "msg": f"Fechamento do caixa {fechamento_caixa.caixa_id} feito com sucesso",
                "fechamento": {
                    "fechamento_id": fechamento_id,
                    "valor_contado_centavos": fechamento_caixa.valor_contado_centavos,
                    "valor_esperado_centavos": fechamento_caixa.valor_esperado_centavos,
                    "diferencia_centavos": fechamento_caixa.diferenca_centavos,
                    "fechamento_em": fechamento_caixa.fechamento_em
                }
            }


