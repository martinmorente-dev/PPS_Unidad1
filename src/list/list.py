"""
List exercise PPS_Unit1.

Author: mmorvar (Martín Morente Vargas)
"""

AUTOR = "mmorvar (Martín Morente Vargas)"
LIST = [6, 14, 11, 3, 2, 1, 15, 19]
MIN = 1
MAX = 20


def check_range(value, min, max):
    return min <= value <= max


def check_if_number_in_list(value, l):
    if not isinstance(l, (list, tuple)):
        raise TypeError("List need to be a list or tuple")
    return value in l


def main():
    print(f"[List exercise - Author: {AUTOR}")

    while True:
        try:
            number = int(input(f"Introduce a number between {MIN} and {MAX}: "))
        except ValueError:
            print("Error: you need to introduce a integer number")
            continue
        if check_range(number, MIN, MAX):
            break
        print(f"Error: the number neet to be between {MIN} and {MAX}")

    if check_if_number_in_list(number, LIST):
        print(f"The {number} is in the list {LIST}")
    else:
        print(f"The {number} is not in the list {LIST}")


if __name__ == "__main__":
    main()
