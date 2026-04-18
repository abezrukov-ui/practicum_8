def find_winner(sentence: str) -> str:
    """
    Determines the winner of the word-chain game "Cities" between Petya and Vasya.
    """
    words = sentence.split()

    for i in range(1, len(words)):
        prev, curr = words[i-1], words[i]

        if prev[-1].lower() != curr[0].lower():

            if (i+1) % 2 == 1:
                return "Вася победил"
            else:
                return "Петя победил"

    if len(words) % 2 == 1:
        return "Петя победил"
    else:
        return "Вася победил"

print(find_winner("Облако осел лопата зр"))
