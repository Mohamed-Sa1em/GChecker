import gcul


class Counter(gcul.Contract):
    """A tiny contract that passes every rule."""

    count: int

    def __init__(self) -> None:
        self.count = 0

    def increment(self, amount: int) -> int:
        assert amount > 0, "Amount must be positive"
        self.count += amount
        return self.count

    def total_for(self, n: int) -> int:
        total = 0
        for i in range(n):
            total += i
        return total // 2
