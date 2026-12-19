from math import pi

from shape import Shape


class Circle(Shape):
    def __init__(self, color: str, radius: float):
        super().__init__(color)
        if radius <= 0:
            raise ValueError("Rrezja duhet të jetë pozitive")
        self.radius = radius

    def calculate_area(self) -> float:
        return pi * self.radius**2

    def calculate_perimeter(self) -> float:
        return 2 * pi * self.radius
