class Account:
    def __init__(self, name) -> None:
        self.name: str = name
        self.balance = float()
        self.transactions = {}
        self.savings = self.Savings()
    
    def __str__(self) -> str:
        return f"\nName: {self.name}\nBalance: {self.balance}\nTransactions: {self.transactions}\n{self.savings}"


    class Savings:
        def __init__(self):
            self.balance = float()
            self.transactions = {}
        
        def __str__(self) -> str:
            return f"Savings account balance: {self.balance}\nSavings account transactions: {self.transactions}"


    def check_amount(self, amount):
        if amount <= 0:
            return True
        else:
            return False
    

    def deposit(self, amount, reason):
        if self.check_amount(amount):
            return False
        
        if reason == "stipendio":
            main_amount = round(amount / 100 * 80, 2)
            saving_amount = amount - main_amount
            self.balance += main_amount
            self.savings.balance += saving_amount
            self.transactions[len(self.transactions) + 1] = [main_amount, reason]
            self.savings.transactions[len(self.savings.transactions) + 1] = [saving_amount, reason]
        else:
            self.balance += amount
            self.transactions[len(self.transactions) + 1] = [amount, reason]
        
        return True
    

    def withdraw(self, amount: float | int, reason: str, account: str = ""):
        if self.check_amount(amount):
            return False
        
        if account == "savings":
            if self.savings.balance >= amount:
                self.savings.balance -= amount
                self.savings.transactions[len(self.savings.transactions) + 1] = [-amount, reason]
                return True
            else:
                print("Withdrawal unsuccesful, not enough funds.")
                return False
        else:
            if self.balance >= amount:
                self.balance -= amount
                self.transactions[len(self.transactions) + 1] = [-amount, reason]
                return True
            else:
                print("Withdrawal unsuccessful, not enough funds.")
                return False
    

    def transfer(self, receiver, amount: int | float, reason: str, savings: str = ""):
        if self.withdraw(amount, reason, savings):
            receiver.deposit(amount, reason)
            print(f"{self.name} sent {amount} to {receiver.name}")
            return True
        
        else: return False
