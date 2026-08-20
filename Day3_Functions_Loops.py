# DAY 3: Logic - Loops and Functions
# This script demonstrates for-loops, while-loops, and user-defined functions.

# 1. FOR LOOP: Multiplication Table of 5
print("----- Multiplication Table of 5 -----")
for i in range(1, 11):  # range(1, 11) gives numbers 1 through 10
    result = 5 * i
    print(f"5 x {i} = {result}")

print("\n")  # Spacer

# 2. WHILE LOOP: Guess the Number Game
secret_number = 7
user_guess = 0  # Initialize with 0 so the loop runs at least once

print("----- Guess the Number Game -----")
print("I am thinking of a number between 1 and 10. Try to guess it!")

# Keep asking until the guess matches the secret
while user_guess != secret_number:
    # The 'input()' function always returns a string, so we convert it to an integer.
    user_guess = int(input("Enter your guess: "))
    
    if user_guess < secret_number:
        print("Too low! Try again.")
    elif user_guess > secret_number:
        print("Too high! Try again.")
    else:
        print("🎉 You got it! The secret number was 7.")

print("\n")

# 3. FUNCTIONS (Reusable blocks of code)

# Function 1: Calculate BMI
def calculate_bmi(weight_kg, height_m):
    """
    Calculates Body Mass Index (BMI).
    Formula: weight (kg) / (height (m) ^ 2)
    """
    bmi = weight_kg / (height_m ** 2)
    return round(bmi, 2)  # round to 2 decimal places

# Function 2: Check if a number is even
def is_even(number):
    """Returns True if the number is even, otherwise False."""
    if number % 2 == 0:  # % is the modulus operator (gives the remainder)
        return True
    else:
        return False

# Calling the functions (executing them)
bmi_result = calculate_bmi(75, 1.80)  # 75kg, 1.8 meters tall
print(f"----- Function Outputs -----")
print(f"Your BMI is: {bmi_result}")

# Checking if 10 and 7 are even
print(f"Is 10 even? {is_even(10)}")
print(f"Is 7 even? {is_even(7)}")