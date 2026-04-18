def unique_chars_in_three_strings(s1: str, s2: str, s3: str) -> str:
    """
    Returns characters that appear in only one of the three strings.
    """
    num = ""
    sum = set(s1 + s2 + s3)

    for i in sum:
        if (i in s1)+(i in s2)+(i in s3)==1:
            num += str(i)
    return num

print(unique_chars_in_three_strings("abcdg", "abcdv", "abcdm"))
