from validators.account_validator import validate_account

class Account:
    def __init__(self, account_id, owner, balance):
        validate_account(account_id, owner, balance)
        self.account_id = account_id
        self.owner = owner
        self.balance = balance