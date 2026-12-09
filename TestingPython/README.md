# charfun: comprobador de palíndromos

Módulo en Python que determina si una cadena es un palíndromo. Ignora mayúsculas, espacios, signos de puntuación y tildes. Incluye un programa interactivo y una batería de tests con `unittest`.

## Índice

1. Descripción
2. Requisitos
3. Estructura del proyecto
4. Cómo funciona
5. Ejemplos de comportamiento
6. Cómo usarlo
7. Tests
8. Limitaciones
9. Autoría

## 1. Descripción

`esPalindromo(cadena)` recibe un texto y responde si se lee igual de izquierda a derecha que de derecha a izquierda, sin tener en cuenta mayúsculas, espacios, puntuación ni acentos. Por tanto, trata como palíndromos frases como "Dábale arroz a la zorra el abad".

## 2. Requisitos

- Python 3.8 o superior.
- Solo biblioteca estándar (`unicodedata`). No hay que instalar dependencias.

## 3. Estructura del proyecto

```
TestingPython/
├── charfun.py          # Módulo con esPalindromo y el programa interactivo
├── README.md
└── tests/
    └── test_charfun.py # Tests unittest
```

## 4. Cómo funciona

### Código

```python
import unicodedata


def esPalindromo(cadena):
    if not isinstance(cadena, str):
        raise TypeError("Se esperaba una cadena")
    nfd = unicodedata.normalize("NFD", cadena)
    limpia = ''.join(c.lower() for c in nfd
                     if unicodedata.category(c) != "Mn" and c.isalnum())
    return bool(limpia) and limpia == limpia[::-1]


def main():
    while True:
        texto = input("Introduce una frase (o 'salir'): ")
        if texto.strip().lower() == "salir":
            break
        print("Es palíndroma" if esPalindromo(texto) else "No es palíndroma")


if __name__ == "__main__":
    main()
```

### Paso a paso

1. **Validación del tipo.** Si la entrada no es `str`, lanza `TypeError`.
2. **Normalización NFD.** `unicodedata.normalize("NFD", cadena)` descompone cada letra acentuada en la letra base más su marca de acento. Por ejemplo, `á` pasa a `a` + `´`.
3. **Limpieza.** Se recorren los caracteres y se conservan solo los alfanuméricos. Las marcas de acento (categoría Unicode `Mn`), los espacios y la puntuación se descartan. El resultado se pasa a minúsculas.
4. **Comparación.** Si no queda ningún carácter, devuelve `False`. Si quedan, compara la cadena limpia con su reverso (`[::-1]`).

### Traza de ejemplo

Entrada: `"Átale, demoníaco Caín, o me delata"`

| Etapa | Valor |
|---|---|
| Tras NFD | `A´tale, demoni´aco Cai´n, o me delata` (acentos como marcas separadas) |
| Tras limpieza | `ataledemoniacocainomedelata` |
| Reverso | `ataledemoniacocainomedelata` |
| Resultado | `True` |

### Coste

Tiempo y memoria lineales, O(n), respecto a la longitud de la cadena. Por eso soporta cadenas muy largas sin problema.

## 5. Ejemplos de comportamiento

| Entrada | Resultado | Motivo |
|---|---|---|
| `"Dábale arroz a la zorra el abad"` | `True` | Ignora tildes y espacios |
| `"Átale, demoníaco Caín, o me delata"` | `True` | Ignora tildes, comas y mayúsculas |
| `"Anita lava la tina"` | `True` | Ignora espacios y mayúsculas |
| `"hola"` | `False` | No coincide con su reverso |
| `""` | `False` | No hay letras ni números |
| `"!!! ..."` | `False` | Solo puntuación |
| `12345` | `TypeError` | La entrada no es `str` |
| `None` | `TypeError` | La entrada no es `str` |

La función devuelve siempre un `bool` auténtico.

## 6. Cómo usarlo

### Programa interactivo

Desde la carpeta del proyecto:

```bash
python3 charfun.py
```

Ejemplo de sesión:

```
Introduce una frase (o 'salir'): Dábale arroz a la zorra el abad
Es palíndroma
Introduce una frase (o 'salir'): hola
No es palíndroma
Introduce una frase (o 'salir'): salir
```

### Como módulo

```python
>>> from charfun import esPalindromo
>>> esPalindromo("Dábale arroz a la zorra el abad")
True
>>> esPalindromo("hola")
False
>>> esPalindromo(123)
Traceback (most recent call last):
  ...
TypeError: Se esperaba una cadena
```

## 7. Tests

Desde la raíz del proyecto:

```bash
python3 -m unittest discover -s tests -v
```

Con `-v` se muestra cada test con su descripción. Si todo va bien, la salida termina en `OK`.

| Test | Qué comprueba |
|---|---|
| `test_cadenas_validas` | Varias cadenas con tildes, mayúsculas y puntuación, mediante subtests |
| `test_cadena_muy_larga` | Que soporte cadenas grandes sin fallar |
| `test_devuelve_booleano` | Que el resultado sea exactamente un `bool` |
| `test_sin_contenido_alfanumerico` | Que una cadena sin letras ni números no sea palíndroma |
| `test_tipos_no_cadena` | Que las entradas que no son `str` lancen `TypeError` |

Para ejecutar un solo test:

```bash
python3 -m unittest tests.test_charfun.TestEsPalindromo.test_cadenas_validas -v
```

## 8. Limitaciones

- La `ñ` se normaliza a `n` (NFD separa la tilde), por lo que `ñ` y `n` se consideran iguales.
- Los dígitos cuentan como caracteres válidos: `"12321"` es palíndromo.
- Solo se tratan acentos y marcas combinantes. Otras variantes, como `ß` frente a `ss`, no se equiparan.
- Las letras de alfabetos distintos del latino se comparan tal cual, sin transliterar.

## 9. Autoría

- Módulo original: Gregorio Coronado Morón.
- Tests: Martín Morente Vargas (mmorvar).
