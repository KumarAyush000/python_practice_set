from basics.lists import ListBasics

lists = ListBasics()


def test_largest_element():
    assert lists.largest_element([4, 9, 1, 20, 7]) == 20
    assert lists.largest_element([-5, -2, -10]) == -2
    assert lists.largest_element([]) is None


def test_second_largest():
    assert lists.second_largest([10, 50, 30, 20]) == 30
    assert lists.second_largest([5, 5, 5]) is None
    assert lists.second_largest([-1, -5, -3]) == -3


def test_remove_duplicates():
    assert lists.remove_duplicates([1, 2, 2, 3, 4, 4, 5]) == [1, 2, 3, 4, 5]
    assert lists.remove_duplicates([]) == []
    assert lists.remove_duplicates([1, 1, 1]) == [1]


def test_element_counter():
    assert lists.element_counter([1, 2, 3, 2, 2, 4], 2) == 3
    assert lists.element_counter([0, 1, 0, 2], 0) == 2
    assert lists.element_counter([], 5) == 0


def test_common_elements():
    assert lists.common_elements([1, 2, 3, 4], [3, 4, 5, 6]) == [3, 4]
    assert lists.common_elements([1, 2], [3, 4]) == []
    assert lists.common_elements([], [1, 2]) == []


def test_zero_to_end():
    assert lists.zero_to_end([1, 0, 2, 0, 3, 0, 4]) == [1, 2, 3, 4, 0, 0, 0]
    assert lists.zero_to_end([0, 0, 1]) == [1, 0, 0]
    assert lists.zero_to_end([]) == []