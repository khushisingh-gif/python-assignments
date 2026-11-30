# Assignment 4: Greatest Common Divisor (GCD) of two integers
import math

# Method 1: Euclidean algorithm
def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return abs(a)

a = int(input("Enter first integer: "))
b = int(input("Enter second integer: "))

print("GCD using Euclidean algorithm:", gcd(a, b))
print("GCD using math.gcd():         ", math.gcd(a, b))
