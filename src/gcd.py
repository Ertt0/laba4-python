def gcd_recurrent(a: int, b: int) -> int:
    """Рекурсивная реализация алгоритма Евклида для нахождения НОД двух целых чисел"""

    if not isinstance(a, int) or not isinstance(b, int):
        raise TypeError("Аргументы должны быть целыми числами")
    
    if a < 0 or b < 0:
        raise ValueError("Числа должны быть неотрицательными")
    
    if b == 0:
        return a
    
    return gcd_recurrent(b, a % b)

def gcd_iterative(a: int, b: int) -> int:
    """Итеративная реализация алгоритма Евклида для нахождения НОД двух целых чисел"""

    if not isinstance(a, int) or not isinstance(b, int):
        raise TypeError("Аргументы должны быть целыми числами")
    
    if a < 0 or b < 0:
        raise ValueError("Числа должны быть неотрицательными")
    while b != 0:
        a, b = b, a % b

    return a