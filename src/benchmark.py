from collections.abc import Callable
from time import perf_counter
from math import log2

from src.sorting import insertion_sorting, quick_sorting
from src.constants import GENERATORS, SEED

def benchmark(sort: Callable[[list[int]], list[int]], lst: list[int]) -> float:
    """Вычисление среднего времени на выполнение алгоритмов сортировки"""

    times = []

    for count in range(5):
        lst_new = lst.copy()
        start = perf_counter()
        sort(lst_new)
        current_res = perf_counter() - start
        times.append(current_res)

    res = sum(times) / len(times) * 1000

    return res

def run_benchmark() -> None:
    """Запуск бенчмара и формирование таблицы в формате markdown"""

    lines = ["| Список | Размер | Сортировка вставками, мс | Быстрая сортировка, мс | Ожидаемая сложность обычной сортировки | Ожидаемая сложность эффективной сортировкиа |",
             "| --- | --- | --- | --- | --- | --- |",
             ]

    for name, generator in GENERATORS:
        for size in (100, 1000):
            lst = generator(size, SEED)
            insertion = benchmark(insertion_sorting, lst)
            quick = benchmark(quick_sorting, lst)

            if name == "Сортированный по возрастанию":
                insertion_complexity = f"O(n) = {size}"
            else:
                insertion_complexity = f"O(n^2) = {size**2}"

            quick_complexity = f"O(n log n) = {size * log2(size)}"
            lines.append(
                f"| {name} | {size} | {insertion:.5f} | {quick:.5f} | {insertion_complexity} | {quick_complexity} |"
            )

    with open("benchmark.md", "w", encoding="utf-8") as file:
        file.write("\n".join(lines) + "\n")

if __name__ == "__main__":
    run_benchmark()


