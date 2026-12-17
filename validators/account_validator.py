def validate_account(account_id, owner, balance):

    if not isinstance(account_id, int) or isinstance(account_id, bool):
        raise TypeError("account_id must be an integer")

    if account_id < 1:
        raise ValueError("account_id must be at least 1")
    
    if not isinstance(owner, str):
        raise TypeError("owner must be a string.")
    if not owner.strip():
        raise ValueError("owner cannot be empty") 

    if not isinstance(balance, (int,float)) or isinstance(balance, bool):
        raise TypeError("balance must be a number.")
    if balance <= 0:
        raise ValueError("initial balance must be greater than 0")


def validate_amount(amount):
    if not isinstance(amount, (int, float)) or isinstance(amount, bool):
        raise TypeError("amount must be a number")
    if amount <= 0:
        raise ValueError("amount must be greater than 0")