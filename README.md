# ATM Project

A simple command-line ATM simulation written in Python. I built it to practice
classes, input validation, error handling, and project structure.

## Features

- Create accounts with an id, owner name, and initial balance
- Deposit money
- Withdraw money (with insufficient balance check)
- Transfer money between two accounts
- View account information
- Input validation for ids, names, and amounts

## Project Structure

```
ATM/
├── main.py                       # Entry point (demo of the ATM features)
├── models/
│   ├── account.py                # Account class
│   └── atm.py                    # ATM class (accounts, deposit, withdraw, transfer)
└── validators/
    └── account_validator.py      # Validation functions
```

## How to Run

Requirements: Python 3.8 or newer. No external packages are needed.

```bash
git clone <your-repository-url>
cd ATM
python main.py
```

## Example

```python
from models.account import Account
from models.atm import ATM

atm = ATM()
atm.add_account(Account(1, "John Doe", 100))
atm.add_account(Account(2, "Jane Doe", 200))

atm.deposit(1, 50)        # John: 150
atm.withdraw(1, 50)       # John: 100
atm.transfer(2, 1, 50)    # Jane: 150, John: 150
```

## Error Handling

Invalid operations raise clear errors, for example:

- `ValueError` for a missing account, a duplicate id, or insufficient balance
- `TypeError` for wrong input types (like a text amount)
