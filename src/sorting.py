def insertion_sorting(lst: list[int]) -> list:
    """Реализация алгоритма сортировки вставками без изменения исходного списка"""

    if not isinstance(lst, list):
        raise TypeError("Аргумент должен быть списком")

    if not all(isinstance(x, int) for x in lst):
        raise TypeError("Все элементы списка должны быть целыми числами")

    if len(lst) <= 1:
        return lst
    
    lst_sort = lst.copy()

    for i in range(1, len(lst_sort)):
        current = lst_sort[i]
        j = i - 1

        while j >= 0 and lst_sort[j] > current:
            lst_sort[j + 1] = lst_sort[j]
            j -= 1
            lst_sort[j + 1] = current

    return lst_sort

def quick_sorting(lst: list[int]) -> list:
    """Реализация алгоритма быстрой сортировки без изменения исходного списка"""

    if not isinstance(lst, list):
        raise TypeError("Аргумент должен быть списком")

    if not all(isinstance(x, int) for x in lst):
        raise TypeError("Все элементы списка должны быть целыми числами")

    if len(lst) <= 1:
        return lst
    
    lst_sort = lst.copy()

    mid_elem = lst_sort[len(lst_sort) // 2]
    left = [x for x in lst_sort if x < mid_elem]
    right = [x for x in lst_sort if x > mid_elem]
    middle = [x for x in lst_sort if x == mid_elem]

    return quick_sorting(left) + middle + quick_sorting(right) 

