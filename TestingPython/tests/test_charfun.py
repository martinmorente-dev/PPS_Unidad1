"""Tests unitarios de esPalindromo (unittest)."""

import unittest

from src.charfun.charfun import esPalindromo

AUTOR = "Martín Morente Vargas (mmorvar)"


def setUpModule():
    """Deja constancia de la autoría en la salida de los tests."""
    print(f"\n[Test esPalindromo - Autor: {AUTOR}]")


class TestEsPalindromo(unittest.TestCase):
    """Batería de pruebas de la función esPalindromo."""

    # Casos parametrizados: (entrada, resultado esperado, descripción).
    # Añadir un caso nuevo = añadir una tupla a la lista.
    CASOS_VALIDOS = [
        ("ana", True, "palabra simple"),
        ("reconocer", True, "palabra larga"),
        ("a", True, "un solo carácter"),
        ("hola", False, "palabra no palíndroma"),
        ("Ana", True, "mayúsculas"),
        ("Anita lava la tina", True, "frase con espacios"),
        ("Anita, lava la tina!", True, "puntuación"),
        ("12321", True, "número palíndromo"),
        ("12345", False, "número no palíndromo"),
        ("Átale, demoníaco Caín, o me delata", True, "tildes"),
        ("Dábale arroz a la zorra el abad", True, "tildes en frase"),
        ("Atale la rata", False, "casi palíndroma"),
        ("pingüino", False, "diéresis no palíndroma"),
        ("Ü ü", True, "diéresis palíndroma"),
        ("   ", None, "solo espacios"),
        ("", None, "cadena vacía"),
        ("¡¿?!", None, "solo puntuación"),
    ]

    def test_cadenas_validas(self):
        """Comprueba el resultado con múltiples cadenas (subTest)."""
        for entrada, esperado, descripcion in self.CASOS_VALIDOS:
            if esperado is None:
                continue  # los casos sin texto útil se prueban aparte
            with self.subTest(descripcion=descripcion, entrada=entrada):
                self.assertEqual(esPalindromo(entrada), esperado)

    def test_sin_contenido_alfanumerico(self):
        """Una cadena sin letras ni números no es una frase palíndroma."""
        for entrada in ("", "   ", "¡¿?!", "\n\t"):
            with self.subTest(entrada=repr(entrada)):
                self.assertEqual(esPalindromo(entrada), False)

    def test_devuelve_booleano(self):
        """El resultado debe ser exactamente un bool."""
        for entrada in ("ana", "hola"):
            with self.subTest(entrada=entrada):
                self.assertIsInstance(esPalindromo(entrada), bool)

    def test_tipos_no_cadena(self):
        """Entradas que no son str deben lanzar TypeError."""
        for entrada in (None, 121, 1.5, True, ["a", "a"], ("a", "a"), {"a": 1}, b"ana"):
            with self.subTest(entrada=repr(entrada)):
                with self.assertRaises(TypeError):
                    esPalindromo(entrada)

    def test_cadena_muy_larga(self):
        """Debe soportar cadenas grandes sin fallar."""
        self.assertEqual(esPalindromo("ab" * 50000 + "ba" * 50000), True)
        self.assertEqual(esPalindromo("a" * 100000 + "b"), False)


if __name__ == "__main__":
    unittest.main()
