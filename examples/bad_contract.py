import gcul


class Broken(gcul.Contract):
    """Breaks several rules on purpose. Add more as you write new rules."""

    count: int

    def __init__(self) -> None:
        self.count = 0

    def spin(self, n: int) -> int:
        while n > 0:  # R001
            n -= 1
        return n

    def half(self, n: int) -> int:
        return n / 2  # R002
