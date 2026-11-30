# Assignment 3: Print the square root of different numbers
import math

numbers = [4, 9, 16, 25, 2, 50]

print("Number  ->  Square root")
for n in numbers:
    print(f"{n:>6}  ->  {math.sqrt(n):.4f}")

# Taking input from the user
x = float(input("Enter a non-negative number: "))
if x >= 0:
    print("Square root:", math.sqrt(x))
else:
    print("Square root of a negative number is not real.")
