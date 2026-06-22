from abc import ABC, abstractmethod

def camel_case(line: str) -> str:
    result = []
    for idx, char in enumerate(line):
        if char.isupper() and idx:
            result.append('_')
        result.append(char.lower())
    return "".join(result)

class Person:
    def __init__(self, first_name: str, last_name: str):
        self.first_name = first_name
        self.last_name = last_name

    @property
    def full_name(self) -> str:
        return f"{self.first_name} {self.last_name}"

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def perimeter(self):
        pass

class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

    def perimeter(self):
        return 2 * (self.length + self.width)

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
        self.pi = 3.14159

    def area(self):
        return self.pi * self.radius**2

    def perimeter(self):
        return 2 * self.radius * self.pi


class SecretResultReached(ValueError):
    pass

def add(x,y):
    total = x + y
    if total == 42:
        raise SecretResultReached("Secret result reached")
    return total

if __name__ == '__main__':
    print(camel_case("helloWorld"))
    print(Person("dddd","asd").full_name)
    print(Rectangle(10,20).area())
    print(Circle(10).perimeter())
    print(add(10,20))

    try:
        add(30,12)
    except ValueError as e:
        assert isinstance(e, SecretResultReached)
        print("found secret result reached:", e)
    else:
        raise ValueError("Unexpected")