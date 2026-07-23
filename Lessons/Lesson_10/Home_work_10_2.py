from abc import ABC, abstractmethod
import math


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
        self.__size_a = size_a
        self.__size_b = size_b
        self.__size_c = size_c
        self.__height = height

    def figure_perimetr(self) -> float:
        p = self.__size_a + self.__size_b + self.__size_c
        return p

    def figure_area(self) -> float:
        s = 0.5 * (self.__size_a * self.__height)
        return s


class Quadrate(Figure):
    def __init__(self, size):
        super().__init__("Quadrate")
        self.__size = size

    def figure_perimetr(self) -> float:
        p = self.__size * 4
        return p

    def figure_area(self) -> float:
        s = self.__size ** 2
        return s


class Round(Figure):
    def __init__(self, radius):
        super().__init__("Round")
        self.__radius = radius

    def figure_perimetr(self) -> float:
        p = round(self.__radius * 2 * math.pi, 2)
        return p

    def figure_area(self) -> float:
        s = round(2 * math.pi * self.__radius ** 2, 2)
        return s


new_triangle_1 = Triangle(2, 2, 3, 2.5)
print(f"Triangle perimeter is {new_triangle_1.figure_perimetr()}, area is {new_triangle_1.figure_area()}")

new_quadrate_1 = Quadrate(3)
print(f"Quadrate perimeter is {new_quadrate_1.figure_perimetr()}, area is {new_quadrate_1.figure_area()}")

new_round_1 = Round(5)
print(f"Round perimeter is {new_round_1.figure_perimetr()}, area is {new_round_1.figure_area()}")