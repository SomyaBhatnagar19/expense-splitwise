from decimal import Decimal, ROUND_DOWN
from .exceptions import InvalidExpenseError, InvalidSplitError

class EqualSplit:

    def calculate(self, amount, participants):

        if not participants:
            raise InvalidSplitError("Participants required")

        amount = Decimal(str(amount))

        if amount <= 0:
            raise InvalidExpenseError("Amount must be positive")

        total_paise = int(amount * 100)

        base, remainder = divmod(
            total_paise,
            len(participants)
        )

        shares = {}

        for index, user in enumerate(participants):
            paise = base + (1 if index < remainder else 0)
            shares[user.user_id] = Decimal(paise) / 100
        return shares

class ExactSplit:
    def calculate(self, amount, participants, values):
        amount = Decimal(str(amount))

        if len(values) != len(participants):
            raise InvalidSplitError("Invalid number of shares")

        shares = {
            user.user_id: Decimal(str(value))
            for user, value in zip(participants, values)
        }

        if any(value < 0 for value in shares.values()):
            raise InvalidSplitError("Shares cannot be negative")

        if sum(shares.values()) != amount:
            raise InvalidSplitError("Shares must equal total")

        return shares

class PercentageSplit:
    def calculate(self, amount, participants, percentages):
        amount = Decimal(str(amount))

        if len(percentages) != len(participants):
            raise InvalidSplitError("Invalid percentages")

        percentages = [Decimal(str(p)) for p in percentages]

        if any(p < 0 for p in percentages):
            raise InvalidSplitError("Percentages cannot be negative")

        if sum(percentages) != Decimal("100"):
            raise InvalidSplitError("Total percentage must be 100")

        total_paise = int(amount * 100)
        shares = {}

        for index, (user, percentage) in enumerate(
            zip(participants, percentages)
        ):
            if index == len(participants) - 1:
                allocated = sum(shares.values())
                share = Decimal(total_paise) / 100 - allocated
            else:
                paise = int(
                    Decimal(total_paise) * percentage / 100
                )
                share = Decimal(paise) / 100

            shares[user.user_id] = share

        return shares
        