# Assignment 2: Round numbers up to the nearest integer
import math

numbers = [4.2, 9.7, -3.5, 7.0, 15.01]

print("Number  ->  Rounded up (ceil)")
for n in numbers:
    print(f"{n:>6}  ->  {math.ceil(n)}")

# Taking input from the user
x = float(input("Enter a number: "))
print("Rounded up value:", math.ceil(x))
