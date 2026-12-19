from circle import Circle
from rectangle import Rectangle
from square import Square


def main():
    shapes = [
        Rectangle("blu", 4, 6),
        Circle("kuq", 3),
        Square("gjelbër", 5),
    ]

    for shape in shapes:
        print(
            f"{type(shape).__name__} ({shape.color}): "
            f"sipërfaqja = {shape.calculate_area():.2f}, "
            f"perimetri = {shape.calculate_perimeter():.2f}"
        )


if __name__ == "__main__":
    main()
