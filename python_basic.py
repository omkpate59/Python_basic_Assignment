from datetime import date


# 1. Print your name, age, and city on one line.
name = "om"
age = 20
city = "valsad"
print(f"{name}, {age}, {city}")

# 2. Add two numbers.
first_number = float(input("Enter the first number: "))
second_number = float(input("Enter the second number: "))
print("Sum:", first_number + second_number)

# 3. Convert Celsius to Fahrenheit.
celsius = float(input("Enter temperature in Celsius: "))
fahrenheit = (celsius * 9 / 5) + 32
print("Temperature in Fahrenheit:", fahrenheit)

# 4. Print a name in uppercase.
print("Name in uppercase:", name.upper())

# 5. Calculate age from birth year.
birth_year = int(input("Enter your birth year: "))
current_age = date.today().year - birth_year
print("Your age is approximately:", current_age)

# 6. Swap two values.
first_value = input("Enter the first value to swap: ")
second_value = input("Enter the second value to swap: ")
first_value, second_value = second_value, first_value
print("After swapping:", first_value, second_value)

# 7. Calculate the area of a rectangle.
length = float(input("Enter the rectangle length: "))
width = float(input("Enter the rectangle width: "))
print("Rectangle area:", length * width)

# 8. Check whether a number is positive, negative, or zero.
number = float(input("Enter a number: "))
if number > 0:
    print("The number is positive.")
elif number < 0:
    print("The number is negative.")
else:
    print("The number is zero.")

# 9. Calculate the average of two numbers.
first_number = float(input("Enter the first number for the average: "))
second_number = float(input("Enter the second number for the average: "))
print("Average:", (first_number + second_number) / 2)