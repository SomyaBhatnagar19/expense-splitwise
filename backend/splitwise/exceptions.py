class ExpenseError(Exception):
    """Parent class for exceptions related to expenses."""

class InvalidExpenseError(ExpenseError):
    """Exception raised for invalid expense data."""
    pass

class InvalidSplitError(ExpenseError):
    """Exception raised for invalid split data."""
    pass