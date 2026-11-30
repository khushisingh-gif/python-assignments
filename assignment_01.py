# Assignment 1: Round numbers down to the nearest integer
import math

numbers = [4.7, 9.2, -3.5, 7.0, 15.99]

print("Number  ->  Rounded down (floor)")
for n in numbers:
    print(f"{n:>6}  ->  {math.floor(n)}")

# Taking input from the user
x = float(input("Enter a number: "))
print("Rounded down value:", math.floor(x))
