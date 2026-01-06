import math

num = float(input("Enter a number: "))

square_root = math.sqrt(num)

ceiling = math.ceil(num)

floor_value = math.floor(num)

factorial_value = math.factorial(int(num))

power_value = math.pow(num, 3)

absolute_value = math.fabs(num)

# Displaying results
print(f"\nSquare root of {num} is: {square_root}")
print(f"Ceiling value of {num} is: {ceiling}")
print(f"Floor value of {num} is: {floor_value}")
print(f"Factorial of {int(num)} is: {factorial_value}")
print(f"{num} raised to power 3 is: {power_value}")
print(f"Absolute value of {num} is: {absolute_value}")
