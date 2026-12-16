
from src.models.pagamentos.pagamentos import Pagamento

from src.database.connections import ConnectionDataBase

from src.decorators.errors import verificar_erros_banco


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
                pagamento_id
        """


        with ConnectionDataBase().connect_sql() as conn:

            cur = conn.execute(sql_query, (pagamento_id,))
            pagamento = cur.fetchone()

            return dict(pagamento) if pagamento is not None else None