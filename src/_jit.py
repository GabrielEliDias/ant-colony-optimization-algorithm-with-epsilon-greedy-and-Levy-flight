"""Liga/desliga o Numba com a variável de ambiente ACO_NUMBA (padrão: ligado).

ACO_NUMBA=0 roda o mesmo código em Python puro. Serve para medir o ganho do Numba
(regra 3 do projeto) e para depurar.
"""
import os

USE_NUMBA = os.environ.get("ACO_NUMBA", "1") != "0"

if USE_NUMBA:
    from numba import njit as _numba_njit

    def njit(func=None, **kwargs):
        kwargs.setdefault("cache", True)
        if func is None:
            return lambda f: _numba_njit(**kwargs)(f)
        return _numba_njit(**kwargs)(func)
else:
    def njit(func=None, **kwargs):
        if func is None:
            return lambda f: f
        return func
