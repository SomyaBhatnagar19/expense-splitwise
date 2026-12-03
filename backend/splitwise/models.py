
from decimal import Decimal


class User:
    def __init__(self, user_id, name, email):
        self.user_id = user_id
        self.name = name
        self.email = email

    def __repr__(self):
        return f"User({self.user_id}, {self.name})"


class Expense:
    def __init__(self, payer, amount, participants):
        self.payer = payer
        self.amount = Decimal(str(amount))
        self.participants = participants

        if self.amount <= 0:
            raise ValueError("Expense amount must be positive")

        if not participants:
            raise ValueError("Participants are required")

    def __repr__(self):
        return f"Expense({self.amount}, paid by {self.payer.name})"
