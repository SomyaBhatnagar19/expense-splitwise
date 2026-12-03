from splitwise.models import User, Expense
from splitwise.splits import EqualSplit
from splitwise.services import ExpenseService


somya = User(1, "Somya", "somya@gmail.com")
rahul = User(2, "Rahul", "rahul@gmail.com")
priya = User(3, "Priya", "priya@gmail.com")

participants = [somya, rahul, priya]

expense = Expense(
    payer=somya,
    amount=1000,
    participants=participants
)

service = ExpenseService()

shares = service.add_expense(
    expense,
    EqualSplit()
)

print("Expense shares:")

for user in participants:
    print(user.name, ":", shares[user.user_id])

print("\nBalances:")

balances = service.balance_sheet.show_balances()

for user_id, balance in balances.items():
    print(f"{user_id}: {balance}")