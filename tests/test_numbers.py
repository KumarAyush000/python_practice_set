from basics.basic_numbers import Basics

basics = Basics()


def test_num_swap():
    assert basics.num_swap(10, 20) == (20, 10)
    assert basics.num_swap(-1, 5) == (5, -1)
    assert basics.num_swap(None, 5) is None


def test_even_odd():
    assert basics.even_odd(4) == "even"
    assert basics.even_odd(7) == "odd"
    assert basics.even_odd(0) == "even"
    assert basics.even_odd(None) is None


def test_largest_num():
    assert basics.largest_num([10, 25, 17]) == 25
    assert basics.largest_num([-5, -2, -10]) == -2
    assert basics.largest_num([]) is None


def test_number_checker():
    assert basics.number_checker(10) == "Positive"
    assert basics.number_checker(-5) == "Negative"
    assert basics.number_checker(0) == "Zero"
    assert basics.number_checker(None) is None


def test_nums_print():
    assert basics.nums_print(5) == [1, 2, 3, 4, 5]
    assert basics.nums_print(0) == []
    assert basics.nums_print(None) is None


def test_mul_table():
    assert basics.mul_table(2) == [
        "2 X 1 = 2",
        "2 X 2 = 4",
        "2 X 3 = 6",
        "2 X 4 = 8",
        "2 X 5 = 10",
        "2 X 6 = 12",
        "2 X 7 = 14",
        "2 X 8 = 16",
        "2 X 9 = 18",
        "2 X 10 = 20",
    ]
    assert basics.mul_table(None) is None


def test_sum_of_numbers():
    assert basics.sum_of_numbers(10) == 55
    assert basics.sum_of_numbers(1) == 1
    assert basics.sum_of_numbers(0) == 0
    assert basics.sum_of_numbers(None) is None


def test_num_of_digits():
    assert basics.num_of_digits(98765) == 5
    assert basics.num_of_digits(-1234) == 4
    assert basics.num_of_digits(0) == 1
    assert basics.num_of_digits(None) is None


def test_number_reverse():
    assert basics.number_reverse(1234) == 4321
    assert basics.number_reverse(100) == 1
    assert basics.number_reverse(0) == 0
    assert basics.number_reverse(None) is None


def test_palindrome_checker():
    assert basics.palindrome_checker(121) is True
    assert basics.palindrome_checker(123) is False
    assert basics.palindrome_checker("madam") is True
    assert basics.palindrome_checker("hello") is False
    assert basics.palindrome_checker(None) is None