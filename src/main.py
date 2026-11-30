"""
Entry point of the project PPS_Unit1.

Author: mmorvar (Martín Morente Vargas)
"""


def menu():
    print("=== PPS Unit 1 - Author (mmorvar) Martín Morente Vargas")
    print("1. Binary to decimal (ex2)")
    print("2. List functions (ex3)")
    print("0. Exit")
    return input("Choose an option: ").strip()


def main():
    while True:
        match menu():
            case "1":
                """ TODO: binary  ex"""
            case "2":
                """TODO: List exercise  """
            case "3":
                """TODO Execute unit test """
            case "4":
                """ TODO: Execute another type of test """
            case _:
                print("Invalid option")
        print()


if __name__ == "__main__":
    main()
