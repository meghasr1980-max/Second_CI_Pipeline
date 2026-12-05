def count_words(text):
    if not isinstance(text, str):
        return 0
    return len(text.split())