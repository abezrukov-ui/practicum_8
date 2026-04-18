def count_unique_chars(text: str) -> int:
        """
        Count how many distinct letters appear in the text.
        """
        return len(set(text))

print(count_unique_chars("abбодтотcd"))

