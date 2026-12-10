import pytest

from src.constants import DUPL_LST, LST, RESORTED_LST, SORTED_DUPL, SORTED_LST
from src.sorting import insertion_sorting, quick_sorting


def test_negative_num_sorting():
    assert quick_sorting(LST) == insertion_sorting(LST) == SORTED_LST

def test_sorted_lst():
    assert quick_sorting(SORTED_LST) == insertion_sorting(SORTED_LST) == SORTED_LST

def test_resorted_lst():
    assert quick_sorting(RESORTED_LST) == insertion_sorting(RESORTED_LST) == SORTED_LST

def test_duplicate_lst():
    assert quick_sorting(DUPL_LST) == insertion_sorting(DUPL_LST) == SORTED_DUPL

def test_empty_lst():
    assert quick_sorting([]) == insertion_sorting([]) == []

def test_one_elem():
    assert quick_sorting([1]) == insertion_sorting([1]) == [1]
