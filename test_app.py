from app import average, is_adult, slugify, discount

def test_average_empty():
    assert average([]) == 0

def test_is_adult_18():
    assert is_adult(18) is True

def test_slugify_punctuation():
    assert slugify("Hello, World!") == "hello-world"

def test_discount():
    assert discount(100, 10) == 90
