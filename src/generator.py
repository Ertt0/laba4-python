from random import Random


def random_generate(n: int, seed: int | None = None) -> list:
    """Реализация генератора случайных чисел"""

    if not isinstance(n, int) or n <= 0:
        raise ValueError("Длина списка должна быть целым положительным числом")
    
    if seed is None:
        generator = Random()
    else:
        generator = Random(seed)

    return [generator.randint(-100, 100) for i in range(n)]

def sort_random_generate(n: int, seed: int | None = None) -> list:
    """Реализация генератора случайных отсортированных чисел"""

    if not isinstance(n, int) or n <= 0:
        raise ValueError("Длина списка должна быть целым положительным числом")

    lst = random_generate(n, seed)
    return sorted(lst)

def reverse_random_generate(n: int, seed: int | None = None) -> list:
    """Реализация генератора случайных чисел в обратном порядке"""

    if not isinstance(n, int) or n <= 0:
        raise ValueError("Длина списка должна быть целым положительным числом") 

    lst = random_generate(n, seed)
    return sorted(lst, reverse=True)

def nearly_random_generate(n: int, seed: int | None = None) -> list:
    """Реализация генератора случайныйх почти отсортированных чисел"""

    if not isinstance(n, int) or n <= 0:
        raise ValueError("Длина списка должна быть целым положительным числом")

    generator = Random(seed)
    count_permutations = generator.randint(1, n-1)
    lst = sort_random_generate(n, seed)

    for permutation in range(count_permutations):
        index1 = generator.randint(0, n - 1)
        index2 = generator.randint(0, n - 1)

        if index1 != index2:
            lst[index1], lst[index2] = lst[index2], lst[index1]

    return lst

def duplicates_random_generate(n: int, seed: int | None = None) -> list:
    """Реализация генератора случайных чисел с большим количеством дубликатов"""

    if not isinstance(n, int) or n <= 0:
        raise ValueError("Длина списка должна быть целым положительным числом")

    generator = Random(seed)
    lst = random_generate(n, seed)

    count_duplicates = generator.randint(1, n-1)

    for duplicate in range(count_duplicates):
        index1 = generator.randint(0, n - 1)
        index2 = generator.randint(0, n - 1)

        lst[index1] = lst[index2]

    return lst


