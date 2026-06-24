import pytest

from misc.utils import calculate_square, is_prime,calculate_average

@pytest.fixture(params=[2,5,10])
def input_num(request):
    return request.param

def test_calculate_square(input_num):
    result = calculate_square(input_num)
    assert result == input_num**2

@pytest.mark.parametrize(
    "input_num, expected",
    [
        ([1,2,3,4,5],3),
        ([10,20,30,40],25)
    ],
)
def test_calculate_average(input_num, expected):
    result = calculate_average(input_num)
    assert result == expected

@pytest.mark.parametrize(
    "input_num, expected",
    [
        (2, True),
        (4, False),
    ]
)
def test_is_prime(input_num, expected):
    assert is_prime(input_num) is expected
