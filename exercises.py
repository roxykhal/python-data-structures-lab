def combine_foods():
   foods = ('banana', 'apple', 'carrot')
   meal = ""

   for food in foods:
       meal += food + " "

   return meal

# Call the function and print the result
print('Exercise 2:', combine_foods())

# Exercise 3: Slicing Tuples
#
# Using the slice operator, assign a new tuple containing only the last two food strings in the foods to a variable named last_two_foods.

def slice_foods():
    foods = ('banana', 'apple', 'carrot')
    last_two_foods = foods[1:3]
    return last_two_foods

# Call the function and print the result
print('Exercise 3:', slice_foods())

# Exercise 4: Dictionaries and String Formatting
#
# Create a dictionary named home_town containing the keys of city, state, and population.
# Using the home_town dictionary, assign to a variable named home_town_message a string with this format: “I was born in <city>, <state> - population of <population>”

def hometown_info():
    home_town = {
        'city': 'San Francisco',
        'state': 'California',
        'population': 883305
    }

    home_town_message = f"I was born in {home_town['city']}, {home_town['state']} - population of {home_town['population']}"
    return home_town_message

# Call the function and print the result
print('Exercise 4:', hometown_info())

# Exercise 5: Iterating Over Dictionary Items
#
# Define an empty list named home_town_items.
# Use a for loop to iterate over the key: value pairs in the home_town dictionary and append a string with the following format to home_town_items: "<key> = <value>"

def list_home_town_items():
    home_town = {
        'city': 'San Francisco',
        'state': 'California',
        'population': 883305
    }
    home_town_items = []

    for key, val in home_town.items():
        home_town_items.append(f"{key} = {val}")

    return home_town_items

# Call the function and print the result
print('Exercise 5:', list_home_town_items())
