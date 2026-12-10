import pytest

from src.constants import NEGATIVE_NUM, NEGATIVE_NUM2
from src.structures import Stack


def test_bool():
    stack = Stack()
    assert len(stack) == 0
    assert bool(stack) is False

def test_add():
    stack = Stack()
    stack.add(NEGATIVE_NUM)
    assert stack.next() == NEGATIVE_NUM

def test_next():
    stack = Stack()
    stack.add(NEGATIVE_NUM)
    assert stack.next() == NEGATIVE_NUM

def test_extraction():
    stack = Stack()
    stack.add(NEGATIVE_NUM)
    assert stack.extraction() == NEGATIVE_NUM

def test_len():
    stack = Stack()
    stack.add(NEGATIVE_NUM)
    stack.add(NEGATIVE_NUM2)
    assert len(stack) == 2

def test_empty_stack_error():
    stack = Stack()
    with pytest.raises(IndexError):
        stack.extraction()
        stack.next()





    


