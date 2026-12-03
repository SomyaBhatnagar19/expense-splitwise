
from .balance import BalanceSheet


class ExpenseService:

    def __init__(self):
        self.expenses = []
        self.balance_sheet = BalanceSheet()

    def add_expense(self, expense, strategy):

        # Calculate individual shares
        shares = strategy.calculate(
            expense.amount,
            expense.participants
        )

        # Update balances
        self.balance_sheet.update_balances(
            expense,
            shares
        )

        # Store the expense
        self.expenses.append(expense)

        return shares
