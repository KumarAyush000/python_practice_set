from basics.strings import Strings

strings = Strings()


def test_reverse_string():
    assert strings.reverse_string("python") == "nohtyp"
    assert strings.reverse_string("") == ""
    assert strings.reverse_string(None) is None


def test_palindrome_checker():
    assert strings.palindrome_checker("madam") is True
    assert strings.palindrome_checker("hello") is False
    assert strings.palindrome_checker("") is True
    assert strings.palindrome_checker(None) is None


def test_vowel_count():
    assert strings.vowel_count("interview") == 4
    assert strings.vowel_count("PYTHON") == 1
    assert strings.vowel_count("") == 0
    assert strings.vowel_count(None) is None


def test_word_freq():
    assert strings.word_freq("banana") == {"b": 1, "a": 3, "n": 2}
    assert strings.word_freq("") == {}
    assert strings.word_freq(None) is None


def test_space_remover():
    assert strings.space_remover("hello world python") == "helloworldpython"
    assert strings.space_remover("   ") == ""
    assert strings.space_remover("") == ""
    assert strings.space_remover(None) is None


def test_first_non_repeating_char():
    assert strings.first_non_repeating_char("swiss") == "w"
    assert strings.first_non_repeating_char("aabbcc") is None
    assert strings.first_non_repeating_char("leetcode") == "l"
    assert strings.first_non_repeating_char("") is None
    assert strings.first_non_repeating_char(None) is None