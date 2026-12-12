


def temErros(retorno_func) -> bool:
    return isinstance(retorno_func, dict) and 'error' in retorno_func

def error(status: int, error: bool, msg: str) -> dict:
    return {"error": error, "status": status, "msg": msg}