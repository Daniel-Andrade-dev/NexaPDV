from src.enums.forma_pagamento import FormaPagamentos
from src.funcs.erros_retornados import error

class PagamentoInvalido:

    @staticmethod
    def verificar_pagamento_invalido(forma_pagamento) -> dict | bool:

        if forma_pagamento == FormaPagamentos.PIX:
            return error(status=400, error=True, msg="Apenas crédito, débito e dinheiro são permitidos")

        if forma_pagamento not in [forma.value for forma in FormaPagamentos]:
            return error(status=400, error=True, msg="Forma de pagamento inválida")

        return True
    
    
    @staticmethod
    def verificar_pagamento_pix_invalido(forma_pagamento_pix) -> dict | bool:

        if forma_pagamento_pix != FormaPagamentos.PIX:
            return error(status=400, error=True, msg="Apenas pagamentos em PIX são permitidos")

        return True
  