
"""
Função para verificar se o retorno das funções retorna 'erro'
"""


def temErros(retorno_func) -> bool:
    return isinstance(retorno_func, dict) and 'erro' in retorno_func