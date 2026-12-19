from shape import Shape


class Rectangle(Shape):
    def __init__(self, color: str, width: float, height: float):
        super().__init__(color)
        if width <= 0 or height <= 0:
            raise ValueError("Gjerësia dhe lartësia duhet të jenë pozitive")
        self.width = width
        self.height = height

    def calculate_area(self) -> float:
        return self.width * self.height

    def calculate_perimeter(self) -> float:
        return 2 * (self.width + self.height)
