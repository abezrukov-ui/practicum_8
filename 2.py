def task2(text: str) -> int:
    """
    Find maximum consecutive identical characters.
    """
    max_count = count = 1

    for i in range(1, len(text)):
        if text[i] == text[i - 1]:
            count += 1
            max_count = max(max_count, count)
        else:
            count = 1

    return max_count

print(task2('kfjvnkerrr'))