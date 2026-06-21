from idlelib.debugger_r import restart_subprocess_debugger


def cube(num):
    return num ** 3

def repeat(val):
    if isinstance(val, str):
        return val * 3
    return str(val) * 2

def custom_power(*num, power=2):
    return [number ** power for number in num]

def revers(num):
    result = 0

    while num > 0:
        reminder = num % 10
        result = result * 10 + reminder
        num //= 10

    return result

def factorial(num):
    if num < 2:
        return num

    return factorial(num - 1) * num

if __name__ == '__main__':
    print('cube 2 = ', cube(2))
    print('cube 3 = ', cube(3))
    print('cube 4 = ', cube(4))
    print('repeat 3 = ', repeat(3))
    print('repeat "4" = ', repeat('4'))
    print('custom power 1,3,5 = ', custom_power(1,3,5,power=3))
    print('custom power 5,7,6 = ', custom_power(5,7,6))
    print('revers 356 =', revers(356))
    print('revers 653 =', revers(653))
    print('factorial 6 = ', factorial(6))
    print('factorial 7 = ', factorial(7))