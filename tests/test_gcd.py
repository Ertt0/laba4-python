import pytest

from src.constants import NEGATIVE_NUM, NEGATIVE_NUM2
from src.gcd import gcd_iterative, gcd_recurrent


def test_gcd():
    assert gcd_recurrent(13, 15) == gcd_iterative(13, 15) == 1

def test_negative_gcd_recurrent():
    with pytest.raises(ValueError):
        assert gcd_recurrent(NEGATIVE_NUM, NEGATIVE_NUM2)

def test_negative_gcd_iterative():
    with pytest.raises(ValueError):
        assert gcd_recurrent(NEGATIVE_NUM, NEGATIVE_NUM2)

