def task1(text: str) -> int:
    """
    Find maximum consecutive whitespace characters.
    """
    max_spaces = 0
    current = 0

    for ch in text:
        if ch.isspace():
            current += 1
            max_spaces = max(max_spaces, current)
        else:
            current = 0

    return max_spaces

print(task1("лолт   длдь   дл"))
