from abc import ABC, abstractmethod


class Figure(ABC):
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def figure_perimetr(self):
        pass

    @abstractmethod
    def figure_area(self):
        pass


class Triangle(Figure):
    def __init__(self, size_a, size_b, size_c, height):
        super().__init__("Triangle")
        self.size_a = size_a
        self.size_b = size_b
        self.size_c = size_c
        self.height = height

    def figure_perimetr(self) -> float:
        p = self.size_a + self.size_b + self.size_c
        return p

    def figure_area(self) -> float:
        s = 0.5 * (self.size_a * self.height)
        return s


class Quadrate(Figure):
    def __init__(self, size):
        super().__init__("Quadrate")
        self.size = size

    def figure_perimetr(self) -> float:
        p = self.size * 4
        return p

    def figure_area(self) -> float:
        s = self.size ** 2
        return s


new_triangle_1 = Triangle(2, 2, 3, 2.5)
print(f"Triangle perimeter is {new_triangle_1.figure_perimetr()}, area is {new_triangle_1.figure_area()}")

new_quadrate_1 = Quadrate(3)
print(f"Quadrate perimeter is {new_quadrate_1 .figure_perimetr()}, area is {new_quadrate_1 .figure_area()}")