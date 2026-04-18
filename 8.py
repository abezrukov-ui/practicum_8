def print_words_by_length(sentence: str) -> None:
    """
    Prints words of the sentence in non-decreasing order of their lengths.
    """
    words = sentence.split()
    min_len = min(len(w) for w in words)
    max_len = max(len(w) for w in words)

    for length in range(min_len, max_len + 1):
        for w in words:
            if len(w) == length:
                print(w, end=" ")

sentence = "Дано предложение напечатать все его слова"
print_words_by_length(sentence)