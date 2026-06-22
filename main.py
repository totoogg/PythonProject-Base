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

if __name__ == '__main__':
    print(camel_case("helloWorld"))
    print(Person("dddd","asd").full_name)

