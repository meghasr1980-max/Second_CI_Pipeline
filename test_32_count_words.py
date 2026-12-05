import importlib

module = importlib.import_module("32_count_words")


def test_count_words_normal():
    assert module.count_words("Hello world from Python") == 4


def test_count_words_empty():
    assert module.count_words("") == 0
    assert module.count_words("   ") == 0