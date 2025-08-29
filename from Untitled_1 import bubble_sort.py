from Untitled_1 import bubble_sort

def test_bubble_sort_empty():
    assert bubble_sort([]) == []

def test_bubble_sort_single_element():
    assert bubble_sort([1]) == [1]

def test_bubble_sort_sorted():
    assert bubble_sort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]

def test_bubble_sort_reverse():
    assert bubble_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]

def test_bubble_sort_duplicates():
    assert bubble_sort([3, 1, 2, 3, 1]) == [1, 1, 2, 3, 3]

def test_bubble_sort_negative_numbers():
    assert bubble_sort([0, -1, 5, -10, 8]) == [-10, -1, 0, 5, 8]

def test_bubble_sort_mixed():
    assert bubble_sort([3, -2, 0, 1, -2]) == [-2, -2, 0, 1, 3]