
from decimal import Decimal


class BalanceSheet:

    def __init__(self):
        self.balances = {}

    def update_balances(self, expense, shares):

        payer_id = expense.payer.user_id

        for user_id, share in shares.items():

            if user_id == payer_id:
                continue

            share = Decimal(str(share))

            self.balances[user_id] = (
                self.balances.get(user_id, Decimal("0")) - share
            )

            self.balances[payer_id] = (
                self.balances.get(payer_id, Decimal("0")) + share
            )

    def show_balances(self):
        return self.balances
