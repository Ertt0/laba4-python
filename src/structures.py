class Stack:
    """Реализация структуры данных стек"""

    def __init__(self):
        self.items = []

    def add(self, item):
        self.items.append(item)

    def extraction(self):
        if not self:
            raise IndexError("Стек не содержит элементов")
        
        return self.items.pop()

    def next(self):
        if not self:
            raise IndexError("Стек не содержит элементов")
        
        return self.items[-1]

    def __len__(self) -> int:
        return len(self.items)