"""
Binary exercise PPS_Unit1.

Author: mmorvar (Martín Morente Vargas)
"""

AUTHOR = "mmorvar (Martín Morente Vargas)"


def isBinary(strbinary):
    if not isinstance(strbinary, str) or strbinary == "":
        return False
    for character in strbinary:
        if character != "0" and character != "1":
            return False
    return True


def main():
    print(f"[Binary exercise - Author: {AUTHOR}]")
    number = input("Introduce a binary number: ")
    if isBinary(number):
        print(f"{number} in decimal is {int(number, 2)}")
    else:
        print("Error: you did not introduce a valid binary number")


if __name__ == "__main__":
    main()
