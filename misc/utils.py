import math

def calculate_square(num):
    return num**2

def calculate_average(nums):
    total = sum(nums)
    average = total / len(nums)
    return average

def is_prime(num):
    for i in range(2, int(math.sqrt(num)) + 1):
        if num % i == 0:
            return False
    return True