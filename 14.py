def play_word_game() -> None:
    """
    Simple word guessing game with 10 attempts.
    """
    word: str = input()
    answ: str = input()
    print('\n' * 25)

    secret: list[str] = ['*'] * len(answ)
    print(word, ''.join(secret), sep='\n')

    for _ in range(10):
        if input('Letter or word (0 - letter, 1 - word)?') == '0':
            ch: str = input()
            for i, c in enumerate(answ):
                if c == ch:
                    secret[i] = ch
            print(''.join(secret))
            if ''.join(secret) == answ:
                print('Victory!')
                break
        elif input() == answ:
            print('Victory!')
            break
        else:
            print('Defeat!')
            break
    else:
        print('Defeat!')

play_word_game()