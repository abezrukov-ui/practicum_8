import keyword

def is_valid_name(name: str) -> bool:
    """
    Checks if a string can be a valid Python identifier.
    """
    # может быть идентификатором
    if not name.isidentifier():
        return False
    #  не является ключевым словом
    if keyword.iskeyword(name):
        return False
    return True

print(is_valid_name("variable"))
print(is_valid_name("2name"))
print(is_valid_name("for"))