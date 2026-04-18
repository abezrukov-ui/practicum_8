def reverse_sentence(sentence: str) -> str:
    """
    Returns the sentence with words in reverse order.
    """
    words = sentence.split()
    reversed_words = words[::-1]

    return " ".join(reversed_words)

print(reverse_sentence(""))
