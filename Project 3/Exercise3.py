# Parent Class
class GeometricShape:

    def area(self):
        pass

    def perimeter(self):
        pass

    def show(self):
        pass


# Rectangle
class Rectangle(GeometricShape):

    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

    def show(self):
        for i in range(self.height):
            print("* " * self.width)


# Square
class Square(GeometricShape):

    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side * self.side

    def perimeter(self):
        return 4 * self.side

    def show(self):
        for i in range(self.side):
            print("* " * self.side)


# Triangle
class Triangle(GeometricShape):

    def __init__(self, base, height, side1, side2):
        self.base = base
        self.height = height
        self.side1 = side1
        self.side2 = side2

    def area(self):
        return (self.base * self.height) / 2

    def perimeter(self):
        return self.base + self.side1 + self.side2

    def show(self):
        for i in range(1, self.height + 1):
            stars = round(self.base * i / self.height)
            spaces = self.base - stars
            print(" " * (spaces // 2) + "*" * stars)


# Circle
class Circle(GeometricShape):

    def __init__(self, radius):
        self.radius = radius

    def area(self):
        pi = 3.14159
        return pi * self.radius * self.radius

    def perimeter(self):
        pi = 3.14159
        return 2 * pi * self.radius

    def show(self):
        r = self.radius

        for y in range(-r, r + 1):
            for x in range(-2 * r, 2 * r + 1):
                if (x / 2) ** 2 + y ** 2 <= r ** 2:
                    print("*", end="")
                else:
                    print(" ", end="")
            print()


# Main Program
while True:

    print("\n===== Geometric Shapes =====")
    print("1. Rectangle")
    print("2. Square")
    print("3. Triangle")
    print("4. Circle")
    print("5. Exit")

    choice = int(input("Choose a shape: "))

    if choice == 1:

        width = int(input("Enter width: "))
        height = int(input("Enter height: "))

        shape = Rectangle(width, height)

    elif choice == 2:

        side = int(input("Enter side: "))

        shape = Square(side)

    elif choice == 3:

        base = int(input("Enter base: "))
        height = int(input("Enter height: "))
        side1 = float(input("Enter first side: "))
        side2 = float(input("Enter second side: "))

        shape = Triangle(base, height, side1, side2)

    elif choice == 4:

        radius = int(input("Enter radius: "))

        shape = Circle(radius)

    elif choice == 5:

        print("Program closed!")
        break

    else:

        print("Invalid choice!")
        continue

    print("\nArea:", shape.area())
    print("Perimeter:", shape.perimeter())

    print("\nShape:")
    shape.show()
