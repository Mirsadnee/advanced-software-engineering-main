from abc import ABC, abstractmethod


class Shape(ABC):
    def __init__(self, color: str):
        if not color.strip():
            raise ValueError("Ngjyra nuk mund të jetë bosh")
        self.color = color

    @abstractmethod
    def calculate_area(self) -> float:
        raise NotImplementedError

    @abstractmethod
    def calculate_perimeter(self) -> float:
        raise NotImplementedError
