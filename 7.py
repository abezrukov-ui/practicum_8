def shortest_word_length(sentence: str) -> int:
    """
    Returns the length of the shortest word in the sentence.
    """
    words = sentence.split()
    lengths = [len(word) for word in words]
    return min(lengths)

print(shortest_word_length(""))
