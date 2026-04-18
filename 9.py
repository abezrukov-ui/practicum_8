def find_duplicate_words(sentence: str) -> list[str]:
    """
    Returns words that appear exactly twice in the sentence.
    """
    words = sentence.split()
    duplicates = []

    for w in set(words):
        if words.count(w) == 2:
            duplicates.append(w)

    return duplicates

sentence = "Дано предложение в нем только два слова одинаковые слова"
print(find_duplicate_words(sentence))