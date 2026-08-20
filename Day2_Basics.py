# DAY 2: Python Basics - Variables, Data Types, and Lists
# This script demonstrates fundamental Python concepts.

# 1. VARIABLES & DATA TYPES
# String (text)
my_name = "Diya karmakar" 
# Integer (whole number)
my_age = 20
# Float (decimal number)
my_height = 5.0
# Boolean (True/False)
is_student = True 

# Printing the variables using an f-string (formatted string) for clean output.
print(f"----- Personal Info -----")
print(f"Name: {my_name}")
print(f"Age: {my_age}")
print(f"Height: {my_height} meters")
print(f"Is currently a student? {is_student}")
print("\n") # Prints a blank line for spacing

# 2. LISTS & LIST OPERATIONS
# Creating a list of favorite movies
favorite_movies = ["Inception", "The Matrix", "Interstellar", "Titanic", "Avatar"]

# Accessing elements using index (0 is the first, -1 is the last)
print(f"My top favorite movie is: {favorite_movies[0]}")
print(f"My least favorite among the top 5 is: {favorite_movies[-1]}")

# Adding a new movie to the list (.append adds to the end)
favorite_movies.append("The Dark Knight")
print(f"\nAdded a new movie. Updated list: {favorite_movies}")

# Removing a movie from the list (.remove deletes the first matching value)
favorite_movies.remove("Titanic")
print(f"Removed 'Titanic'. Updated list: {favorite_movies}")

# Looping through the list with an index (enumerate gives us the position and value)
print("\n----- My Complete Movie List -----")
for index, movie in enumerate(favorite_movies, start=1):
    print(f"{index}. {movie}")