class RList:
    def __init__(self, data, next=None):
        self.data = data
        self.next = next

    def add_head(self, data):
        self.next = RList(self.data, self.next)
        self.data = data

    def add_tail(self, data):
        node = self
        while node.next is not None:
            node = node.next
        node.next = RList(data)

    def remove_all(self, value):
        node = self
        while node.next is not None:
            if node.next.data == value:
                node.next = node.next.next
            else:
                node = node.next

        if self.data == value:
            if self.next is not None:
                self.data = self.next.data
                self.next = self.next.next
            else:
                raise ValueError(
                    "Неможливо видалити останній елемент: список стане порожнім"
                )

    def remove_even_values(self):
        node = self
        while node.next is not None:
            if isinstance(node.next.data, (int, float)) and node.next.data % 2 == 0:
                node.next = node.next.next
            else:
                node = node.next

        while isinstance(self.data, (int, float)) and self.data % 2 == 0:
            if self.next is not None:
                self.data = self.next.data
                self.next = self.next.next
            else:
                raise ValueError(
                    "Неможливо видалити останній елемент: список стане порожнім"
                )

    def print_forward(self):
        parts = []
        node = self
        while node is not None:
            parts.append(str(node.data))
            node = node.next
        print(" -> ".join(parts))

    def sort_desc(self):
        values = self.to_list()
        values.sort(reverse=True)
        node = self
        for value in values:
            node.data = value
            node = node.next

    @property
    def Length(self):
        count = 0
        node = self
        while node is not None:
            count += 1
            node = node.next
        return count

    @Length.setter
    def Length(self, new_length):
        if new_length < 1:
            raise ValueError("Довжина списку не може бути меншою за 1")

        current = self.Length
        if new_length > current:
            for _ in range(new_length - current):
                self.add_tail(0)
        elif new_length < current:
            node = self
            for _ in range(new_length - 1):
                node = node.next
            node.next = None

    def to_list(self):
        values = []
        node = self
        while node is not None:
            values.append(node.data)
            node = node.next
        return values

    def __str__(self):
        return f"{self.data} -> {self.next}" if self.next else str(self.data)

    def __repr__(self):
        return f"RList({self.to_list()})"
