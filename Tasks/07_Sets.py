# Task 1: Create Unique List
#
# Description:
# Given:
# numbers = [1, 2, 2, 3, 4, 4, 5]
#
# Remove duplicate values
# using a set.
#
# Convert the result back to a list.
#
# Store the result in a new variable
# and print it.

print('-' * 10, 'Task 1: Create Unique List', sep='\n')

numbers = [1, 2, 2, 3, 4, 4, 5]
numbers_set = set(numbers)
numbers = list(numbers_set)

print('Result:', numbers)

# or
# unique_numbers = list(set(numbers))
#
# print(unique_numbers)

# Task 2: Add Elements
#
# Description:
# Given:
# nums = {1, 2, 3}
#
# Add the numbers 4 and 5
# to the set.
#
# Print the final set.

print('-' * 10, 'Task 2: Add Elements', sep='\n')

nums = {1, 2, 3}

nums.add(4)
nums.add(5)

print('Result:', nums)

# Task 3: Remove Elements
#
# Description:
# Given:
# nums = {1, 2, 3, 4, 5}
#
# Remove the number 3
# from the set.
#
# Print the final set.

print('-' * 10, 'Task 3: Remove Elements', sep='\n')

nums = {1, 2, 3, 4, 5}
nums.remove(3)

print('Result:', nums)

# Task 4: Common Elements
#
# Description:
# Given:
# set1 = {1, 2, 3, 4}
# set2 = {3, 4, 5, 6}
#
# Find the elements
# that exist in both sets.
#
# Use set intersection.
#
# Store the result in a new variable
# and print it.

print('-' * 10, 'Task 4: Common Elements', sep='\n')

set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}
set3 = set1.intersection(set2)

print('Result:', set3)

# Task 5: Difference
#
# Description:
# Given:
# set1 = {1, 2, 3, 4}
# set2 = {3, 4, 5, 6}
#
# Find the elements
# that exist in set1
# but do not exist in set2.
#
# Use set difference.
#
# Store the result in a new variable
# and print it.

print('-' * 10, 'Task 5: Difference', sep='\n')

set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}
set3 = set1.difference(set2)

print('Result:', set3)

# Task 6: Loop Through Set
#
# Description:
# Given:
# nums = {10, 20, 30}
#
# Go through the set
# using a for loop.
#
# Print each element
# on a separate line.

print('-' * 10, 'Task 6: Loop Through Set', sep='\n')

nums = {10, 20, 30}

for num in nums:
    print(num)

print('Result: done')

# Task 7: Remove Duplicates Without set()
#
# Description:
# Given:
# numbers = [1, 2, 2, 3, 4, 4, 5]
#
# Create a new list
# containing only unique values.
#
# Keep the elements
# in their original order.
#
# Do not use set().
#
# Print the final list.

print('-' * 10, 'Task 7: Remove Duplicates Without set()', sep='\n')

numbers = [1, 2, 2, 3, 4, 4, 5]
unique_numbers = []

for num in numbers:
    if num not in unique_numbers:
        unique_numbers.append(num)

print('Result:', unique_numbers)

# Task 8: Common Elements
#
# Description:
# Given:
# numbers_1 = [1, 2, 3, 4]
# numbers_2 = [3, 4, 5, 6]
#
# Find the elements
# that appear in both lists.
#
# Use sets to find
# the common values.
#
# Store the result in a new variable
# and print it.

print('-' * 10, 'Task 8: Common Elements', sep='\n')

numbers_1 = [1, 2, 3, 4]
numbers_2 = [3, 4, 5, 6]

common_elements = set(numbers_1) & set(numbers_2)
# or
# common_elements = set(numbers_1).intersection(set(numbers_2))

print('Result:', common_elements)

# Task 9: Unique Values
#
# Description:
# Given:
# numbers = [1, 2, 2, 3, 3, 3, 4]
#
# Find all unique values
# from the list.
#
# Use a set.
#
# Store the result in a new variable
# and print it.

print('-' * 10, 'Task 9: Unique Values', sep='\n')

numbers = [1, 2, 2, 3, 3, 3, 4]

unique_values = set(numbers)
# or
# unique_values = []
# for num in numbers:
#     if num not in unique_values:
#         unique_values.append(num)

print('Result:', unique_values)

# Task 10: Product Barcodes by Country
#
# Description:
# Given a list of product barcodes.
#
# Create a dictionary where:
# - the key is a country code
#   extracted from each barcode;
# - the value is a set of all barcodes
#   that belong to that country.
#
# Include only country codes
# that have at least one product.
#
# Process all barcodes
# and return the completed dictionary.

print('-' * 10, 'Task 10: Product Barcodes by Country', sep='\n')

country_codes = ['754', '690','450', '479']

products = ['4506436054267', '7547682958186', '6900626469201',
            '7543817559796', '7544194259711', '6900590565047',
            '6901237511586', '4502714135954', '4500295752923',
            ]


def dict_frame(codes_country, product):
    result = {}

    for code in codes_country:
        for prod in product:
            if prod[:3] == code:
                result[code] = set()

    return result


def run(products_code):
    result = dict_frame(country_codes, products_code)

    for code in products_code:
        result[code[:3]].add(code)

    return result


print('Result:', run(products), sep='\n')

# Task 11: Movies
#
# Description:
# Given:
# - a collection of users and the movies they watched;
# - a collection containing all available movies.
#
# Find the movies
# that were watched by every user.
#
# Find the movies
# that were watched by no users.
#
# For the user 'Ann',
# recommend movies that were watched
# by at least one other user,
# but were not watched by Ann.
#
# Store each result
# in a separate variable
# and print them.

print('-' * 10, 'Task 11: Movies', sep='\n')

all_movies = ['Inception', 'The Matrix', 'Interstellar', 'Tenet', 'Avatar', 'Titanic', 'Gravity']

watched_movies = {
    'Ann': {'Inception', 'Interstellar', 'Tenet'},
    'Bob': {'Inception', 'Avatar', 'Titanic'},
    'Kate': {'Interstellar', 'Gravity', 'Avatar', 'Inception'}
}


def recommendation(watched: dict[str, set[str]], movies: list[str],
                   user: str) -> dict[str, set[str]]:
    data = {'all_watched': set(), 'no_one_watched': set(), 'for_user': set()}

    movie_everyone_watched = watched[user].copy()
    all_watched_movies = set()
    watched_movies_without_user = set()

    for person, watch_movie in watched.items():
        movie_everyone_watched = movie_everyone_watched.intersection(watch_movie)
        all_watched_movies = all_watched_movies.union(watch_movie)

        if person == user:
            continue

        watched_movies_without_user = watched_movies_without_user.union(watch_movie)

    data['all_watched'] = movie_everyone_watched
    data['no_one_watched'] = set(movies).difference(all_watched_movies)
    data['for_user'] = watched_movies_without_user.difference(watched[user])

    return data


result = recommendation(watched_movies, all_movies, 'Ann')
print('Result:', result, sep='\n')

# Task 12: Skill analysis
#
# Description:
# There are skill sets for two teams:
#
# team_a = {
#     'Ann': {'Python', 'SQL', 'Git'},
#     'Bob': {'Python', 'HTML'},
#     'Kate': {'Python', 'Git', 'Docker'}
# }
#
# team_b = {
#     'Mike': {'Python', 'SQL'},
#     'Ann': {'Python', 'Docker'},
#     'John': {'HTML', 'CSS', 'Git'}
# }
#
# Write a function skill_analysis(team_a, team_b) that returns a dictionary with three sets:
# - 'common_skills' — skills that appear in both teams;
# - 'only_team_a' — skills that appear only in the first team;
# - 'only_team_b' — skills that appear only in the second team.
#
# Important: if the same skill appears for several people, it should still appear only once in the result.
#
# Bonus: add 'all_skills' — all unique skills from both teams.

print('-' * 10, 'Task 12: Skill analysis', sep='\n')

team_a = {
    'Ann': {'Python', 'SQL', 'Git'},
    'Bob': {'Python', 'HTML'},
    'Kate': {'Python', 'Git', 'Docker'}
}

team_b = {
    'Mike': {'Python', 'SQL'},
    'Ann': {'Python', 'Docker'},
    'John': {'HTML', 'CSS', 'Git'}
}


def skill_analysis(team_1, team_2):
    result = {}
    only_team_1 = set()
    only_team_2 = set()

    for skills_1 in team_1.values():
        only_team_1.update(skills_1)

    for skills_2 in team_2.values():
        only_team_2.update(skills_2)

    result['common_skills'] = only_team_1 & only_team_2
    result['only_team_a'] = only_team_1 - only_team_2
    result['only_team_b'] = only_team_2 - only_team_1
    result['all_skills'] = only_team_1 | only_team_2

    return result


print('Result:', skill_analysis(team_a, team_b), sep='\n')

# Task 13: Missing Numbers
#
# Description:
# Given a list of numbers where some numbers are duplicated and some are missing:
# numbers = [1, 4, 2, 7, 4, 3, 8, 2, 10]
#
# Write a function find_missing_numbers() that finds all numbers that are missing
# from the list in the range from 1 to the largest number in the list.
#
# For the given list, the result should be:
# {5, 6, 9}
#
# Conditions:
# - duplicates should not affect the result;
# - the result must be a set;
# - do not use set(numbers) to find the missing numbers;
# - do not use count().
#
# Bonus: if the list contains only consecutive numbers with no gaps, return an empty set.

print('-' * 10, 'Task 13: Missing Numbers', sep='\n')

some_numbers = [1, 4, 2, 7, 4, 3, 8, 2, 10]


def find_current_numbers(numbers):
    result = set()
    largest_number = numbers[0]

    for number in numbers:
        if number > largest_number:
            largest_number = number

    for number in range(1, largest_number):
        if number not in numbers:
            result.add(number)

    return result


print('Result:', find_current_numbers(some_numbers))

# Task 14: Exclusive Skills
#
# Description:
# Create a function exclusive_skills(team_1, team_2) that receives two team dictionaries.
#
# The function should return a set of skills that exist
# only in the first or only in the second team, but not in both teams.
#
# Example:
# team_1 = {
#     'John': {'Python', 'SQL', 'Git'},
#     'Bob': {'Python', 'Docker'}
# }
#
# team_2 = {
#     'Alice': {'Python', 'Java'},
#     'Mike': {'JavaScript', 'Docker'}
# }
#
# Result:
# {'SQL', 'Git', 'Java', 'JavaScript'}
#
# Use set operations. Do not check each skill manually with if.

print('-' * 10, 'Task 14: Exclusive Skills', sep='\n')

team_1 = {
    'John': {'Python', 'SQL', 'Git'},
    'Bob': {'Python', 'Docker'}
}

team_2 = {
    'Alice': {'Python', 'Java'},
    'Mike': {'JavaScript', 'Docker'}
}


def exclusive_skills(team_1, team_2):
    skills_1 = set()
    skills_2 = set()

    for skills in team_1.values():
        skills_1.update(skills)

    for skills in team_2.values():
        skills_2.update(skills)

    return skills_1.symmetric_difference(skills_2)


print('Result:', exclusive_skills(team_1, team_2))

# Task 15: Login Sessions
#
# Description:
# Given a list of user actions:
# actions = [
#     ('Anna', 'login'),
#     ('John', 'login'),
#     ('Anna', 'logout'),
#     ('Anna', 'login'),
#     ('John', 'login'),
#     ('Kate', 'logout')
# ]
#
# Write a function:
# process_sessions(actions)
#
# Track which users currently have an active session.
#
# Rules:
# - login makes a user active;
# - login for an already active user is an invalid action;
# - logout removes a user from the active users;
# - logout for an inactive user is also invalid;
# - every successful login increases that user's login count;
# - do not modify the original actions list.
#
# Return:
# (login_counts, active_users)
#
# Example:
# login_counts = {'Anna': 2, 'John': 1}
# active_users = {'Anna'}
#
# Bonus:
# also return the total number of invalid actions.
# For the example above, it is 2.

print('-' * 10, 'Task 15: Login Sessions', sep='\n')

actions = [
    ('Anna', 'login'),
    ('John', 'login'),
    ('Anna', 'logout'),
    ('Anna', 'login'),
    ('John', 'login'),
    ('Kate', 'logout')
]


def process_sessions(actions):
    login_counts = {}
    active_users = set()
    error_count = 0

    for name, status in actions:
        if status == 'login' and name not in active_users:
            active_users.add(name)
            login_counts[name] = login_counts.get(name, 0) + 1
        elif status == 'logout' and name in active_users:
            active_users.remove(name)
        else:
            error_count += 1

    return login_counts, active_users, error_count


print('Result:', process_sessions(actions))

# Task 16: Inventory Comparison
#
# Description:
# Given two dictionaries with product quantities:
# old_stock = {
#     'apple': 10,
#     'banana': 5,
#     'milk': 8,
#     'bread': 4
# }
#
# new_stock = {
#     'apple': 7,
#     'banana': 5,
#     'milk': 12,
#     'cheese': 3
# }
#
# Write a function:
# compare_inventory(old_stock, new_stock)
#
# Create a changes dictionary only for products
# present in both dictionaries whose quantity changed.
#
# The value is: new_quantity - old_quantity.
# Example: {'apple': -3, 'milk': 4}
#
# Also find:
# - added — a set of newly added products;
# - removed — a set of products no longer present.
#
# Return:
# (changes, added, removed)
#
# Bonus:
# return the product with the largest absolute
# quantity change as the fourth value.
# For a tie, keep the product that appeared earlier in old_stock.
# If changes is empty, return None.

print('-' * 10, 'Task 16: Inventory Comparison', sep='\n')

old_stock = {
    'apple': 10,
    'banana': 5,
    'milk': 8,
    'bread': 4
}


new_stock = {
    'apple': 7,
    'banana': 5,
    'milk': 12,
    'cheese': 3
}


def compare_inventory(old_stock, new_stock):
    changes = {}
    largest_product = None
    largest_product_value = None

    for product, quantity in old_stock.items():
        if product in new_stock and quantity != new_stock[product]:
            if largest_product is None:
                largest_product = product
                largest_product_value = abs(new_stock[product] - quantity)
                changes[product] = new_stock[product] - quantity
                continue

            if abs(new_stock[product] - quantity) > largest_product_value:
                largest_product = product
                largest_product_value = abs(new_stock[product] - quantity)

            changes[product] = new_stock[product] - quantity

    old_stock_product = set(old_stock)
    new_stock_product = set(new_stock)

    added = new_stock_product - old_stock_product
    removed = old_stock_product - new_stock_product

    return changes, added, removed, largest_product


print('Result:\n', compare_inventory(old_stock, new_stock))
