
from src.models.pagamentos.pagamentos import Pagamento

from src.database.connections import ConnectionDataBase

from src.decorators.errors import verificar_erros_banco

from src.enums.status_pagamento import StatusPagamento

class PagamentosRepository:

    @verificar_erros_banco
    def inserir_pagamentos(self, pagamentos: Pagamento) -> dict:

        sql_query = """
            INSERT INTO pagamentos (
                caixa_id,
                venda_finalizada_id,
                forma_pagamento,
                valor_total_centavos,
                valor_pago_centavos,
                feito_em,
                status
            ) VALUES(?,?,?,?,?,?,?)
        """

        with ConnectionDataBase().connect_sql() as conn:

            cur = conn.execute(sql_query, (
                pagamentos.caixa_id,
                pagamentos.venda_finalizada_id,
                pagamentos.forma_pagamento,
                pagamentos.valor_total_centavos,
                pagamentos.valor_pago_centavos,
                pagamentos.feito_em,
                pagamentos.status.value
            ))

            return {
                "sucesso": True, 
                "msg": "Registro do pagamento feito com sucesso",
                "pagamento": {
                    "pagamento_id": cur.lastrowid,
                    "caixa_id": pagamentos.caixa_id,
                    "venda_finalizada_id": pagamentos.venda_finalizada_id,
                    "forma_pagamento": pagamentos.forma_pagamento,
                    "valor_total_centavos": pagamentos.valor_total_centavos,
                    "valor_pago_centavos": pagamentos.valor_pago_centavos,
                    "feito_em": pagamentos.feito_em,
                    "status": pagamentos.status.value
                }
            }

    @verificar_erros_banco
    def buscar_pagamentos_id(self, pagamento_id: int):

        sql_query = """
            SELECT
                pagamento_id,
                caixa_id,
                venda_finalizada_id,
                forma_pagamento,
                valor_total_centavos,
                valor_pago_centavos,
                feito_em,
                status
            FROM 
                pagamentos
            WHERE 
                pagamento_id = ?
        """

        with ConnectionDataBase().connect_sql() as conn:

            cur = conn.execute(sql_query, (pagamento_id,))
            pagamento = cur.fetchone()

            return dict(pagamento) if pagamento is not None else None


    @verificar_erros_banco
    def atualizar_dados_pagamento(self, dados_pagamento: dict) -> dict:

        sql_query = """
            UPDATE
                pagamentos
            SET 
                venda_finalizada_id = ?,
                forma_pagamento = ?,
                valor_pago_centavos = ?,
                feito_em = ?,
                status = ?
            WHERE
                pagamento_id = ?
        """

        with ConnectionDataBase().connect_sql() as conn:

            cur = conn.execute(sql_query, (
                dados_pagamento.get("venda_finalizada_id", None),
                dados_pagamento.get("forma_pagamento", None),
                dados_pagamento.get("valor_pago_centavos", 0),
                dados_pagamento.get("feito_em", None),
                StatusPagamento.PAGO,
                dados_pagamento.get("pagamento_id", None)
            ))

            return {
                "sucesso": "Dados do pagamento atualizado com sucesso" if cur.rowcount > 0 else "Ocorreu um erro para atualizar os dados do pagamento",
            }


    @verificar_erros_banco
    def cancelamento_pagamento(self, pagamento_id: int) -> dict:

        sql_query = """
            UPDATE
                pagamentos
            SET
                status = ? 
            WHERE
                pagamento_id = ?
        """

        with ConnectionDataBase().connect_sql() as conn:

            cur = conn.execute(sql_query, (
                StatusPagamento.CANCELADO,
                pagamento_id
            ))

            return {
                "sucesso": "Pagamento cancelado" if cur.rowcount > 0 else "Não foi possível cancelar o pagamento"
            }


    @verificar_erros_banco
    def total_pagamentos_feitos(self, caixa_id: int):

        sql_query = """
            SELECT
                caixa_id,
                forma_pagamento,
                COALESCE(SUM(valor_total_centavos), 0) AS valor_centavos
            FROM
                pagamentos
            WHERE
                caixa_id = ? AND forma_pagamento IS NOT NULL
            GROUP BY
                caixa_id,
                forma_pagamento
        """

        with ConnectionDataBase().connect_sql() as conn:
            cur = conn.execute(sql_query, (caixa_id,))

            pagamentos = cur.fetchall()
            return [dict(pagamento) for pagamento in pagamentos]