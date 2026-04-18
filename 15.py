def play_bulls_and_cows() -> None:
    """
    Bulls and Cows game: guess a 4-digit number in 10 attempts.
    """
    print("Ведущий, введите четырехзначное число с неповторяющимися цифрами:")
    secret_number: str = input()
    print("\n" * 25)
    victory: bool = False
    print("Игрок, у вас 10 попыток, чтобы отгадать число!")
    attempt: int = 1

    while attempt <= 10:
        guess: str = input("Введите ваш вариант: ")
        bulls: int = 0
        cows: int = 0

        i: int = 0
        while i < 4:
            if guess[i] == secret_number[i]:
                bulls += 1
            i += 1

        i = 0
        while i < 4:
            j: int = 0
            while j < 4:
                if guess[i] == secret_number[j] and i != j:
                    cows += 1
                    break
                j += 1
            i += 1

        print(f"Быков: {bulls} Коров: {cows}")

        if bulls == 4:
            victory = True
            break

        attempt += 1

    if victory:
        print("\nПобеда!")
    else:
        print(f"\nПроигрыш! Загаданное число было: {secret_number}")