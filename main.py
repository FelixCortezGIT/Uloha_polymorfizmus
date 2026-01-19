class Shape:
    def area(self):
        pass


class Rectangle(Shape):
    def __init__(self, sirka, vyska):
        self.sirka = sirka
        self.vyska = vyska

    def area(self):
        return self.sirka * self.vyska


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14159 * (self.radius ** 2)


class RightTriangle(Shape):
    def __init__(self, zakladna, vyska):
        self.zakladna = zakladna
        self.vyska = vyska

    def area(self):
        return 0.5 * self.zakladna * self.vyska


tvar = [
    Rectangle(3, 4),
    Circle(2),
    RightTriangle(5, 2)
]

for i in tvar:
    print(type(i).__name__, i.area())
