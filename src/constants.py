from src.generator import (
    duplicates_random_generate,
    nearly_random_generate,
    random_generate,
    reverse_random_generate,
    sort_random_generate,
)

LEN_LST: int = 13
NEGATIVE_NUM: int = -13
NEGATIVE_NUM2: int = -15
LST: list = [11, 13, 15, -10]
SORTED_LST: list = [-10, 11, 13, 15]
RESORTED_LST: list = [15, 13, 11, -10]
DUPL_LST: list = [10, 15, 10, 13]
SORTED_DUPL: list = [10, 10, 13, 15]
SEED: int = 9

GENERATORS: list = [
    ("Случайный", random_generate),
    ("Сортированный по возрастанию", sort_random_generate),
    ("Сортированный по убыванию", reverse_random_generate),
    ("Почти сортированный", nearly_random_generate),
    ("С повторами", duplicates_random_generate),
]

N_GENERATORS: list = [
    random_generate,
    sort_random_generate,
    reverse_random_generate,
    nearly_random_generate,
    duplicates_random_generate,
]
