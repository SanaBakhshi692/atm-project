from models.account import Account
from validators.account_validator import validate_amount

class ATM:

    def __init__(self):
        self.accounts = []

    def find_account(self, account_id):
        for account in self.accounts:
            if account.account_id == account_id:
                return account
        raise ValueError("account not found")

    def add_account(self,account):
        if not isinstance(account, Account):
            raise TypeError("account must be an Account")

        if any(existing.account_id == account.account_id for existing in self.accounts):
            raise ValueError("an account with this id already exists")
                    
        self.accounts.append(account)
        return "account added successfully!"

    def withdraw(self, account_id, amount):
        validate_amount(amount)
        account = self.find_account(account_id)

        if amount > account.balance:
            raise ValueError("insufficient balance")
        account.balance -= amount

        return "Withdraw was successful!"


    def deposit(self, account_id, amount):

        validate_amount(amount)
        account = self.find_account(account_id)

        account.balance += amount
        return "Deposit was successful!"

    def account_info(self, account_id):
        account = self.find_account(account_id)
        return {"Account_id": account.account_id, "Owner":account.owner, "Balance":account.balance}

    def transfer(self, from_account_id, to_account_id ,amount):
        validate_amount(amount)

        if from_account_id == to_account_id:
            raise ValueError("cannot transfer to the same account")

        sender = self.find_account(from_account_id)
        receiver = self.find_account(to_account_id)

        if amount > sender.balance:
            raise ValueError("insufficient balance")
        
        sender.balance -= amount
        receiver.balance += amount

        return f"{amount} was transferred from {sender.owner} to {receiver.owner} successfully!"