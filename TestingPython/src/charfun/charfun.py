r"""
charfun.py
Programa que determina si una cadena proporcionada por el
usuario es palíndroma. Para ello se preguntará por teclado al
usuario tantas veces como quiera hasta que escriba la palabra
salir.
Ultima Modificación. 21/11/2024
Autor. Gregorio Coronado Morón
Dependencias. Unicodedata
"""

import unicodedata


def esPalindromo(texto):
    if not isinstance(texto, str):
        raise TypeError("Se esperaba una cadena")
    nfd = unicodedata.normalize("NFD", texto)
    limpio = "".join(
        c.lower() for c in nfd if unicodedata.category(c) != "Mn" and c.isalnum()
    )
    if not limpio:
        return False
    return limpio == limpio[::-1]
