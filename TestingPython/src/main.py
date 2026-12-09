"""Punto de entrada: pide frases al usuario hasta que escriba 'salir'."""

from src.charfun.charfun import esPalindromo

AUTOR = "Martín Morente Vargas (mmorvar)"


def main():
    print(f"=== Detector de palíndromos - Autor: {AUTOR} ===")
    while True:
        frase = input("Introduce una frase (o escribe 'salir' para terminar): ")
        if frase.strip().lower() == "salir":
            print("Programa finalizado.")
            break
        if esPalindromo(frase):
            print("La frase es palíndroma.")
        else:
            print("La frase no es palíndroma.")


if __name__ == "__main__":
    main()
