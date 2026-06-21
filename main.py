
def cube(num):
    return num ** 3

def repeat(val):
    if isinstance(val, str):
        return val * 3
    return str(val) * 2

def custom_power(*num, power=2):
    return [number ** power for number in num]


if __name__ == '__main__':
    print('cube 2 = ', cube(2))
    print('cube 3 = ', cube(3))
    print('cube 4 = ', cube(4))
    print('repeat 3 = ', repeat(3))
    print('repeat "4" = ', repeat('4'))
    print('custom power 1,3,5 = ', custom_power(1,3,5,power=3))
    print('custom power 5,7,6 = ', custom_power(5,7,6))
