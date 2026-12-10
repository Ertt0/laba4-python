import pytest

from src.constants import GENERATORS, LEN_LST, N_GENERATORS, NEGATIVE_NUM, SEED
from src.generator import random_generate


def test_random_generate():
    for generator in GENERATORS:
        assert len(generator[1](LEN_LST)) == LEN_LST

def test_seed_random_generate():
    a_generator = random_generate(LEN_LST, SEED)
    b_generator = random_generate(LEN_LST, SEED)

    assert a_generator == b_generator

def test_negative_n():
    for generator in N_GENERATORS:
        with pytest.raises(ValueError):
            generator(NEGATIVE_NUM)


        