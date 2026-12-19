def is_palindrome(text):
    """Ignore whitespace and capitalization."""
    cleaned = "".join(text.split()).lower()
    return cleaned == cleaned[::-1]
