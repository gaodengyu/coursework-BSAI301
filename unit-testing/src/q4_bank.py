from dataclasses import dataclass

@dataclass
class BankAccount:
    owner: str
    balance: int = 0

    def __post_init__(self):
        if not isinstance(self.owner, str):
            raise ValueError("owner must be a string")
        if self.owner.strip() == "":
            raise ValueError("owner name cannot be empty")
        if not isinstance(self.balance, int):
            raise ValueError("balance must be an integer")
        if self.balance < 0:
            raise ValueError("balance cannot be negative")

    def deposit(self, amount: int) -> None:
        if not isinstance(amount, int):
            raise ValueError("amount must be integer")
        if amount <= 0:
            raise ValueError("deposit amount must be > 0")
        self.balance += amount

    def withdraw(self, amount: int) -> None:
        if not isinstance(amount, int):
            raise ValueError("amount must be integer")
        if amount <= 0:
            raise ValueError("withdraw amount must be > 0")
        if amount > self.balance:
            raise ValueError("insufficient funds")
        self.balance -= amount

    def transfer_to(self, other: "BankAccount", amount: int) -> None:
        # atomic: perform withdrawals and deposit only if both valid
        if not isinstance(other, BankAccount):
            raise ValueError("destination must be BankAccount")
        if not isinstance(amount, int):
            raise ValueError("amount must be integer")
        if amount <= 0:
            raise ValueError("transfer amount must be > 0")
        if amount > self.balance:
            raise ValueError("insufficient funds")
        # perform atomic operation
        self.balance -= amount
        other.balance += amount
