from models.account import Account
from models.atm import ATM

def main():
    atm = ATM()
    atm.add_account(Account(1, "John Doe", 100))
    atm.add_account(Account(2, "Jane Doe", 200))

    try:
        print(atm.deposit(1, 50))
        print(atm.withdraw(1, 50))
        print(atm.account_info(1))
        print(atm.transfer(2, 1, 50))
    except (ValueError, TypeError) as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()