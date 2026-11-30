"""
Entry point of the project PPS_Unit1.

Author: mmorvar (Martín Morente Vargas)
"""

import unittest
from pathlib import Path

import pytest

from src.binary.binary import main as main_binary
from src.list.list import main as main_list

ROOT = Path(__file__).resolve().parent.parent


def run_unittest():
    suite = unittest.defaultTestLoader.discover(
        str(ROOT / "tests"), pattern="test_unittest.py", top_level_dir=str(ROOT)
    )
    unittest.TextTestRunner(verbosity=2).run(suite)


def run_pytest():
    pytest.main(["-v", str(ROOT / "tests" / "test_pytest.py")])


def menu():
    print("=== PPS Unit 1 - Author (mmorvar) Martín Morente Vargas")
    print("1. Binary to decimal (ex2)")
    print("2. List functions (ex3)")
    print("3. Run unit tests")
    print("4. Run pytest")
    print("5. Exit")
    return input("Choose an option: ").strip()


def main():
    while True:
        match menu():
            case "1":
                main_binary()
            case "2":
                main_list()
            case "3":
                run_unittest()
            case "4":
                run_pytest()
            case "5":
                break
            case _:
                print("Invalid option")
        print()


if __name__ == "__main__":
    main()
