# IS601 - Module 4

Another interactive calculator app that uses a modular design and has 100% test coverage

---

## Project Structure

```
.
├── app/
│   ├── __init__.py              # Package marker
│   ├── operation/
│   │   └── __init__.py          # Arithmetic functions (add, subtract, multiply, divide)
│   ├── calculation/
│   │   └── __init__.py          # Calculation class & CalculationFactory
│   └── calculator/
│       └── __init__.py          # Calculator with history management & REPL
├── tests/
│   ├── __init__.py
│   ├── test_operations.py       # Parameterized tests for operations
│   ├── test_calculations.py     # Parameterized tests for Calculation & Factory
│   └── test_calculator.py       # Tests for Calculator, parsing & history
├── main.py                      # Application entry point
├── requirements.txt
├── .gitignore
├── .github/
│   └── workflows/
│       └── python-app.yml       # GitHub Actions workflows
└── README.md
```

---

## Setup

### 1. Clone the repository

```bash
git clone <your-repo-url>
cd <repo-folder>
```

### 2. Create & activate a virtual environment

```bash
# Create
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (macOS / Linux)
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## Usage

Run the calculator:

```bash
python main.py
```

### Available commands

| Command | Description |
|---|---|
| `add <n1> <n2>` | Addition |
| `subtract <n1> <n2>` | Subtraction |
| `multiply <n1> <n2>` | Multiplication |
| `divide <n1> <n2>` | Division |
| `help` | Show help text |
| `history` | Display past calculations |
| `clear` | Clear calculation history |
| `exit` | Quit the REPL |

---

## Testing

Run the full test suite with coverage:

```bash
pytest --cov=app tests/
```

Verify 100 % coverage:

```bash
coverage report --fail-under=100
```
---
