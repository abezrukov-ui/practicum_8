def find_char_with_three_occurrences(text: str) -> str:
    """
    Returns the character that appears exactly three times in the text.
    """
    freq = {}

    for char in text:
        if char in freq:
            freq[char] += 1
        else:
            freq[char] = 1

    for char, count in freq.items():
        if count == 3:
            return char

print(find_char_with_three_occurrences("helllo"))