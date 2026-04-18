def find__words(sentence: str) -> list[str]:
    """
       Returns words that are different from the first word
       and contain no repeating letters.
    """
    words = sentence.split()
    unique_word = []
    first_word = words[0]

    for word in words:
        if word != first_word and len(set(word)) == len(word):
            unique_word.append(word)

    return unique_word

print(find__words(" кот собака птица рыба"))