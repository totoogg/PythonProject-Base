def camel_case(line: str) -> str:
    result = []
    for idx, char in enumerate(line):
        if char.isupper() and idx:
            result.append('_')
        result.append(char.lower())
    return "".join(result)

if __name__ == '__main__':
    print(camel_case("helloWorld"))


