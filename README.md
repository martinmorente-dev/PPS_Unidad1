# PPS_Unidad1

Practical assignment for **Puesta en Producción Segura** (Unit 1), Cybersecurity Specialist Course, IES Campanillas.

**Author:** mmorvar (Martín Morente Vargas)

## Description

A small Python 3 project made of two programs and two test suites, all reachable from a single interactive menu:

| Exercise | Description | File |
|---|---|---|
| 1 | Programming languages classification | `lenguajes.pdf` |
| 2 | Binary to decimal converter (`esBinario`) | `src/binary/binary.py` |
| 3 | Number in range and in list (`estaEnRango`, `estaEnLista`) | `src/list/list.py` |
| 4 | Test suite with `unittest` | `tests/test_unittest.py` |
| 5 | Test suite with `pytest` | `tests/test_pytest.py` |

## Requirements

- **Python 3.10 or higher** (the menu uses `match`/`case`)
- `pip` and the `venv` module
- Git (to clone the repository)

Check your Python version:

```bash
python3 --version
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/PPS_Unidad1.git
cd PPS_Unidad1
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
```

> **Kali Linux / Debian / Ubuntu:** installing packages with `pip` outside a virtual environment fails with `externally-managed-environment` (PEP 668). Always use the virtual environment. If `venv` is missing, run `sudo apt install python3-full python3-venv`.

### 3. Activate it

| System | Command |
|---|---|
| Linux / macOS | `source venv/bin/activate` |
| Windows (CMD) | `venv\Scripts\activate` |
| Windows (PowerShell) | `venv\Scripts\Activate.ps1` |

The prompt should now start with `(venv)`. You need to activate the environment **every time you open a new terminal**.

### 4. Install the dependencies

```bash
pip install -r requirements.txt
```

The only external dependency is `pytest`. Verify it:

```bash
pytest --version
```

## Usage

Run everything from the project root (`PPS_Unidad1/`) with the virtual environment activated.

### Interactive menu (recommended)

```bash
python -m src.main
```

```
=== PPS Unit 1 - Author: mmorvar (Martín Morente Vargas) ===
1. Binary to decimal (ex2)
2. List functions (ex3)
3. Run unittest tests (ex4)
4. Run pytest tests (ex5)
0. Exit
```

### Running each part separately

```bash
python -m src.binary.binary      # Exercise 2: binary to decimal
python -m src.list.list          # Exercise 3: range and list check
```

Example session for exercise 2:

```
Introduce a binary number: 1001
1001 in decimal is 9
```

## Running the tests

```bash
python -m unittest discover -s tests -t . -v     # Exercise 4 (unittest)
python -m pytest -v                              # Exercise 5 (pytest)
```

A successful run ends with `OK` (unittest) or `N passed` (pytest).

## Project structure

```
PPS_Unidad1/
├── lenguajes.pdf
├── src/
│   ├── __init__.py
│   ├── main.py              # interactive menu
│   ├── binary/
│   │   ├── __init__.py
│   │   └── binary.py        # isBinary + binary to decimal program
│   └── list/
│       ├── __init__.py
│       └── list.py          # range and list functions
├── tests/
│   ├── __init__.py
│   ├── conftest.py          # pytest configuration (author header)
│   ├── test_unittest.py     # exercise 4
│   └── test_pytest.py       # exercise 5
├── .gitignore
├── requirements.txt
└── README.md
```

## Troubleshooting

| Problem | Solution |
|---|---|
| `error: externally-managed-environment` | Create and activate the virtual environment (steps 2 and 3) |
| `ModuleNotFoundError: No module named 'pytest'` | Activate the virtual environment and run `pip install -r requirements.txt` |
| `ModuleNotFoundError: No module named 'src'` | Run the commands from the project root, using `python -m ...` |
| `SyntaxError` on `match` | Python is older than 3.10; upgrade it |
| `Ran 0 tests` (unittest) | Test files must be named `test_*.py` and test methods must start with `test_` |
