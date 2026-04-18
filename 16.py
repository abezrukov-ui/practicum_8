def check_parentheses(text: str) -> bool:
    """
    Checks if round parentheses in the text are correctly balanced.
    """
    balance = 0

    for ch in text:
        if ch == '(':
            balance += 1
        elif ch == ')':
            balance -= 1
            if balance != 0:

                return False

    return balance == 0