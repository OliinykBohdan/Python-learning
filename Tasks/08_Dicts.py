# Task 1: Access Values
#
# Description:
# user = {
#     'name': 'Alex',
#     'age': 25,
#     'city': 'Kyiv'
# }
#
# Print:
# name
# city

print('-' * 10, 'Task 1: Access Values', sep='\n')

user = {
    'name': 'Alex',
    'age': 25,
    'city': 'Kyiv',
}

print('name:', user['name'] )
print('city:', user['city'])

# Task 2: Add New Key
#
# Description:
# user = {
#     'name': 'Alex',
#     'age': 25
# }
#
# Add a key:
# 'city': 'Kyiv'
# Print the dictionary

print('-' * 10, 'Task 2: Add New Key', sep='\n')

user = {
    'name': 'Alex',
    'age': 25,
}

user['city'] = 'Kyiv'

print(user)

# Task 3: Update Value
#
# Description:
# user = {
#     'name': 'Alex',
#     'age': 25
# }
#
# Change the age to 26

print('-' * 10, 'Task 3: Update Value', sep='\n')

user = {
    'name': 'Alex',
    'age': 25,
}

user['age'] = 26

print(user)

# Task 4: Loop Through Dict
#
# Description:
#
# user = {
#     'name': 'Alex',
#     'age': 25,
#     'city': 'Kyiv'
# }
#
# Print all keys and values in the format:
# name: Alex
# age: 25
# city: Kyiv

print('-' * 10, 'Task 4: Loop Through Dict', sep='\n')

user = {
    'name': 'Alex',
    'age': 25,
    'city': 'Kyiv',
}

for key, value in user.items():
    print(f'{key}: {value}')

# Task 5: Check Key
#
# Description:
# user = {
#     'name': 'Alex',
#     'age': 25
# }
#
# Check:
# if 'city' exists → print the value
# if not → 'Key not found'

print('-' * 10, 'Task 5: Check Key', sep='\n')

user = {
    'name': 'Alex',
    'age': 25,
}

city = user.get('city', 'Key not found')

print(city)

# Task 6: Count Characters
#
# Description:
# text = 'hello'
#
# Count how many times each character appears
# Use a dict
#
# Expected result:
# {'h': 1, 'e': 1, 'l': 2, 'o': 1}

print('-' * 10, 'Task 6: Count Characters', sep='\n')

text = 'hello'
text_dict = {}

for char in text:
    if char in text_dict:
        text_dict[char] += 1
    else:
        text_dict[char] = 1

print(text_dict)

# Task 7: Find Max Value
#
# Description:
# scores = {
#     'Alex': 50,
#     'John': 75,
#     'Mike': 60
# }
#
# Find:
# who has the highest score
#
# Print:
# John: 75
# without using max()

print('-' * 10, 'Task 7: Find Max Value', sep='\n')

scores = {
    'Alex': 50,
    'John': 75,
    'Mike': 60
}

max_name = None
max_score = None

for key, value in scores.items():
    if max_score is None or value > max_score:
        max_name = key
        max_score = value

print(f'{max_name}: {max_score}')

# Task 8: Add with Accumulation
#
# Description:
# cart = {}
#
# The user enters:
# a product
# a quantity
#
# The program should:
# if the product is new → add it
# if the product already exists → add the quantity to the existing one

print('-' * 10, 'Task 8: Add with Accumulation', sep='\n')

cart = {}
while True:
    product = input('Enter product name or exit: ')
    if product == 'exit':
        break

    try:
        quantity = int(input('Enter quantity: '))

    except ValueError:
        print('Please enter a numeric value.')
        continue

    cart[product] = cart.get(product, 0) + quantity
    print(cart)

# Task 9: Remove Partially
#
# Description:
# cart = {
#     'apple': 5,
#     'banana': 3
# }
#
# The user enters:
# a product
# a quantity to remove

print('-' * 10, 'Task 9: Remove Partially', sep='\n')

cart = {
    'apple': 5,
    'banana': 3
}

while True:
    product = input('Enter product name or exit: ')
    if product == 'exit':
        break
    elif product not in cart:
        print('Product not found')
        continue

    try:
        quantity = int(input('Enter removal quantity: '))

    except ValueError:
        print('Please enter a numeric value.')
        continue

    if quantity <= 0:
        print('Please enter a positive number.')
        continue
    elif quantity >= cart[product]:
            del cart[product]
    elif quantity < cart[product]:
            cart[product] -= quantity

    print(cart)

# Task 10: Invert Dictionary
#
# Description:
# {'a': 1, 'b': 2, 'c': 3}
#
# Task:
# swap keys and values
#
# Result:
# {1: 'a', 2: 'b', 3: 'c'}

print('-' * 10, 'Task 10: Invert Dictionary', sep='\n')

dictionaries_1 = {'a': 1, 'b': 2, 'c': 3}

dictionaries_2 = {
    value: key
    for key, value in dictionaries_1.items()
}

print(dictionaries_2)

# Task 11: Count Frequency
#
# Description:
# Given a list:
# ['apple', 'banana', 'apple', 'orange', 'banana']
#
# Task:
# count how many times each element appears
#
# Result:
# {'apple': 2, 'banana': 2, 'orange': 1}

print('-' * 10, 'Task 11: Count Frequency', sep='\n')

fruits = ['apple', 'banana', 'apple', 'orange', 'banana']
fruit_count = {}

for fruit in fruits:
    fruit_count[fruit] = fruit_count.get(fruit, 0) + 1

print(fruit_count)

# Task 12: Student Scores
#
# Description:
# Create a dictionary where:
# - the key is the student's name;
# - the value is the student's score.
#
# Then:
# - print all students and their scores;
# - find and print the student with the highest score.
#
# Example:
# {
#     'John': 85,
#     'Emma': 92,
#     'Mike': 78,
#     'Anna': 95
# }
#
# Expected output:
# John: 85
# Emma: 92
# Mike: 78
# Anna: 95
#
# Best student: Anna (95)

print('-' * 10, 'Task 12: Student Scores', sep='\n')

students_results = {
                    'John': 85,
                    'Emma': 92,
                    'Mike': 78,
                    'Anna': 95
}

for student, score in students_results.items():
    print(f'{student}: {score}')

best_student = max(students_results, key=students_results.get)

print(f'\nBest student: {best_student} ({students_results[best_student]})')

# Task 13: Inventory
#
# Description:
# inventory = {
#     'Sword': 1,
#     'Potion': 5,
#     'Shield': 1,
#     'Arrow': 20
# }
#
# Print every item in the following format:
# Sword: 1
# Potion: 5
# Shield: 1
# Arrow: 20
#
# Then calculate and print the total number of items.
#
# Result:
# Total items: 27

print('-' * 10, 'Task 13: Inventory', sep='\n')

inventory = {
    'Sword': 1,
    'Potion': 5,
    'Shield': 1,
    'Arrow': 20
}

total_items = 0

for item, value in inventory.items():
    print(f'{item}: {value}')
    total_items += value

print(f'\nTotal items: {total_items}')

# Task 14: Delivery countries
#
# Description:
# There is a dictionary containing the countries available for delivery and the approximate delivery time,
# in days, to the relevant country.
#
# Task:
# The view_delivery function must return a string to be displayed somewhere in the interface,
# listing all these countries separated by \n.
#
# An example of the string, when viewed using repr:
# 'Argentina\nBrazil\nCanada\nMexico\nUSA'

print('-' * 10, 'Task 14: Delivery countries', sep='\n')

delivery_countries = {'Argentina': 4, 'Brazil': 3,
                      'Canada': 2, 'Mexico': 2, 'USA': 1}

def view_delivery():
    text = ''

    for country in delivery_countries:
        text += f'{country}\n'

    return text[:-1]

print('Result:', repr(view_delivery()))

# Task 15: Delivery countries 2
#
# Description:
# Continuation of Task 14. Countries are now stored not in alphabetical order,
# but in the order in which they were added. There is one country to which delivery
# has not yet been implemented, but is planned (Peru).
#
# Task:
# The view_delivery function must return a string to be displayed somewhere in the interface,
# listing all the countries to which delivery is available, separated by \n.
#
# - The countries must be listed in the string in ALPHABETICAL order.
# - Countries to which delivery is not yet available must not be included in the list.
#
# An example of a string, as seen when printed using repr:
# 'Argentina\nBrazil\nCanada\nMexico\nUSA'

print('-' * 10, 'Task 15: Delivery countries 2', sep='\n')

delivery_countries_2 = {'USA': 1, 'Canada': 2, 'Mexico': 2,
                      'Brazil': 3, 'Argentina': 4, 'Peru': None}


def view_delivery():
    text = ''

    for country in sorted(delivery_countries_2):
        if delivery_countries_2[country]:
            text += f'{country}\n'

    return text[:-1]


print('Result:', repr(view_delivery()))

# Task 16: Dictionaries
#
# Description:
# purchases = [
#     'apple',
#     'banana',
#     'apple',
#     'orange',
#     'banana',
#     'apple',
#     'kiwi'
# ]
#
# Create a dictionary where:
# - the key is the product name;
# - the value is how many times the product appears.
#
# Result:
# {
#     'apple': 3,
#     'banana': 2,
#     'orange': 1,
#     'kiwi': 1
# }
#
# Print the dictionary.
#
# Bonus:
# Find and print the product that was purchased the most times.
#
# Restrictions:
# - Do not use collections.Counter.
# - Do not use dict.setdefault().

print('-' * 10, 'Task 16: Dictionaries', sep='\n')

purchases = [
    'apple',
    'banana',
    'apple',
    'orange',
    'banana',
    'apple',
    'kiwi'
]

purchases_dict = {}

for product in purchases:
    if product in purchases_dict:
        purchases_dict[product] += 1
    else:
        purchases_dict[product] = 1

common_product = max(purchases_dict, key=purchases_dict.get)

print(f'Result: {purchases_dict}\n'
      f'Most purchased product \'{common_product}\' (quantity {purchases_dict[common_product]})')

# Task 17: Dictionaries + Strings
#
# Description:
# text = 'Python python Java PYTHON java C++ python'
# Count how many times each word appears.
#
# Requirements:
# - Ignore letter case.
# - Store the result in a dictionary.
#
# Result:
# {
#     'python': 4,
#     'java': 2,
#     'c++': 1
# }
#
# Bonus:
# Print the most frequent word and its count.
#
# Restrictions:
# - Do not use Counter.
# - Do not use count().
# - Do not sort the dictionary.

print('-' * 10, 'Task 17: Dictionaries + Strings', sep='\n')

text = 'Python python Java PYTHON java C++ python'
text_list = text.split()
text_dict = {}

for word in text_list:
    word = word.lower()

    if word in text_dict:
        text_dict[word] += 1
    else:
        text_dict[word] = 1

frequent_word = max(text_dict, key=text_dict.get)

print(f'Result:, {text_dict}\n'
      f'Most frequent word: {frequent_word} ({text_dict[frequent_word]})')

# Task 18: Dictionaries
#
# Description:
# inventory = {
#     'Sword': 1,
#     'Potion': 5,
#     'Shield': 1,
#     'Arrow': 20,
#     'Apple': 7,
#     'Helmet': 2
# }
#
# Create TWO new dictionaries:
# low_stock  - items with quantity less than 5
# high_stock - items with quantity greater than or equal to 5
#
# Result:
# low_stock:
# {
#     'Sword': 1,
#     'Shield': 1,
#     'Helmet': 2
# }
#
# high_stock:
# {
#     'Potion': 5,
#     'Arrow': 20,
#     'Apple': 7
# }
#
# Restrictions:
# - Do not modify the original dictionary.
# - Do not use dictionary comprehensions.
#
# Bonus:
# Print the total quantity of items in each new dictionary.

print('-' * 10, 'Task 18: Dictionaries', sep='\n')

inventory = {
    'Sword': 1,
    'Potion': 5,
    'Shield': 1,
    'Arrow': 20,
    'Apple': 7,
    'Helmet': 2
}

low_stock = {}
high_stock = {}

total_quantity_low = 0
total_quantity_high = 0

for key, value in inventory.items():
    if value < 5:
        low_stock[key] = value
        total_quantity_low += value
    else:
        high_stock[key] = value
        total_quantity_high += value

print(f'Low stock: {low_stock} | Total quantity: {total_quantity_low}\n'
      f'High stock: {high_stock} | Total quantity: {total_quantity_high}')

# Task 19: Celsius - Fahrenheit
#
# Write a function called convert_temp_data that returns a new dictionary.
#
# Description:
# - The convert_temp_data function takes a dictionary or an iterable [(key, value), ...)
# object as an argument. An example of such an argument is provided in the example.py file
# (you do not need to modify it; simply use it as an argument).
# - The convert_temp_data function must return a new dictionary in which all temperature
# values in degrees Celsius have been converted to Fahrenheit. Do not modify the
# convert_temperature function; simply use it.
# - In the new dictionary, any invalid temperature values must be None only.
# The idea is that the key with the measurement time should remain, but with a value of None.
# - Round correctly converted values to 2 decimal places.

print('-' * 10, 'Task 19: Celsius - Fahrenheit', sep='\n')

temps_celsius = {
    '06:00': -1.5,
    '07:00': -1000000.0,  # Incorrect data.
    '08:00': 2.8,
    '09:00': 5.6,
    '10:00': 8.4,
    '11:00': 11.2,
    '12:00': 14.7,
    '13:00': 17.0,
    '14:00': 18.3,
    '15:00': 19.1,
    '16:00': 19.4,
    '17:00': 18.8,
    '18:00': 17.0,
    '19:00': 14.5,
    '20:00': 11.2,
    '21:00': None,  # No measurement was taken.
    '22:00': 4.0
}


def convert_temperature(temp_celsius: float | int, /) -> float | None:
    if temp_celsius < -273.15:
        return False
    return temp_celsius * 9 / 5 + 32


def convert_temp_data(data) -> dict[str, float | None]:
    temps_fahrenheit = {}

    if isinstance(data, dict):
        data = data.items()

    for time, temp in data:
        if temp == None or temp < -273.15 or temp > 1.4 * 10**32:
            temps_fahrenheit[time] = None
        else:
            temp_fahrenheit = round(convert_temperature(temp), 2)
            temps_fahrenheit[time] = temp_fahrenheit

    return temps_fahrenheit


print('Temperature readings in degrees Fahrenheit:', convert_temp_data(temps_celsius), sep='\n')

# Task 20: Number of words
#
# Description:
# Create a class called WordCounter that takes a string of text.
# Add a method called count that returns a dictionary where:
# - the key is a word
# - the value is the number of times it appears in the text

print('-' * 10, 'Task 20: Number of words', sep='\n')


class WordCounter:
    def __init__(self, words):
        self.words = words

    def count(self):
        words_dict = {}
        words_list = self.words.lower().split()

        for word in words_list:
            word = word.strip('! ? , . : ;')

            if word not in words_dict:
                words_dict[word] = 1
            else:
                words_dict[word] += 1

        return words_dict


counter = WordCounter('?Hello!!! HI! hello!! HELlo., hi')

print('Result:', counter.count())

# Task 21: Dictionary of vowels and consonants
#
# Description:
# Write a function that takes a string and returns a dictionary containing
# the counts of vowels and consonants.

print('-' * 10, 'Task 21: Dictionary of vowels and consonants', sep='\n')


def vowels_and_consonants(text):
    vowels_chars = 'aeiouy'
    consonants_chars = 'bcdfghjklmnpqrstvwxz'
    dict_chars = {}

    for char in text:
        char = char.lower()

        if char in vowels_chars:
            dict_chars['vowels'] = dict_chars.get('vowels', 0) + 1
        elif char in consonants_chars:
            dict_chars['consonants'] = dict_chars.get('consonants', 0) + 1

    return dict_chars


print('Result:', vowels_and_consonants('Text'))

# Task 22: ShoppingCart.
#
# Description:
# Create a ShoppingCart class. The add(product, price) method adds an item.
# The total() method returns the sum of all prices.

print('-' * 10, 'Task 22: ShoppingCart.', sep='\n')


class ShoppingCart:
    def __init__(self):
        self.cart = {}

    def add(self, product, price):
        self.cart[product] = self.cart.get(product, 0) + price

    def total(self):
        total_price = 0

        for price in self.cart.values():
            total_price += price

        return total_price


user = ShoppingCart()

user.add('apple', 100)
user.add('apple', 100)
user.add('apple', 100)
user.add('orange', 200)
user.add('orange', 200)

print('Cart:', user.cart, sep='\n')
print('\nTotal price:', user.total())

# Task 23: Top player
#
# Description:
# Create a ScoreTable class. The add(name, points) method adds points to a player.
# The top_player() method returns the name of the player with the highest score.

print('-' * 10, 'Task 23: Top player', sep='\n')


class ScoreTable:
    def __init__(self):
        self.scores = {}

    def add(self, name, points):
        self.scores[name] = self.scores.get(name, 0) + points

    def top_player(self):
        if not self.scores:
            return None

        top_player = max(self.scores, key=self.scores.get)

        return top_player


game = ScoreTable()

game.add('Alex', 9)
game.add('John', 7)

print('Top player:', game.top_player())

# Task 24: List + logic
#
# Description:
# Given a list of numbers:
# numbers = [10, 3, 5, 10, 8, 3, 7, 5, 12, 8, 3]
#
# Find the first number that appears exactly once in the list.
#
# For the given list, the result should be:
# 7
#
# Restrictions:
# - do not use set();
# - do not use collections.Counter;
# - do not use list.count();
# - do not modify the original list.
#
# Bonus: make the algorithm return None if there is no number that appears exactly once.

print('-' * 10, 'Task 24: List + logic', sep='\n')

numbers = [10, 3, 5, 10, 8, 3, 7, 5, 12, 8, 3]
counts = {}
found = False

for number in numbers:
    counts[number] = counts.get(number, 0) + 1

for number in numbers:
    if counts[number] == 1:
        print('First unique number in list:', number)
        found = True
        break

if not found:
    print('Result:', None)

# Task 25: Student grades
#
# Description:
# There are two dictionaries containing data on students and their grades for two semesters.
#
# 1) Find students who appear in both semesters.
# 2) Find students who appear only in the second semester.
# 3) Find students whose grades are the same across both semesters.

print('-' * 10, 'Task 25: Student grades', sep='\n')

sem1 = {'Ann': 85, 'Bob': 90, 'Kate': 75}
sem2 = {'Bob': 88, 'Kate': 75, 'Mike': 92}

key_sem1 = sem1.keys()
key_sem2 = sem2.keys()

stud_both_sem = key_sem1 & key_sem2
stud_app_in_second_sem = key_sem2 - key_sem1

items_sem1 = sem1.items()
items_sem2 = sem2.items()

stud_grade_across_sem = items_sem1 & items_sem2

print('Students in both semesters:', stud_both_sem,
      'Students appeared in the second semester:', stud_app_in_second_sem,
      'The grade is the same across semesters:', stud_grade_across_sem, sep='\n')

# Task 26: Average price
#
# Description:
# Write a function that takes a dictionary of product prices and returns the average price.
# If the dictionary is empty, return 0.

print('-' * 10, 'Task 26: Average price', sep='\n')


def average_price(prices):
    if not prices:
        return 0

    total = 0

    for price in prices.values():
        total += price

    return total / len(prices)


print('Average price:', average_price({}))

# Task 27: First letter stats
#
# Description:
# Write a function that takes a list of words and returns a dictionary where:
# - the key is the first letter of the word;
# - the value is the number of words starting with that letter.

print('-' * 10, 'Task 27: First letter stats', sep='\n')


def first_letter_stats(words):
    words_dict = {}

    for word in words:
        word = word.lower()

        words_dict[word[0]] = words_dict.get(word[0], 0) + 1

    return words_dict


print('First letter stats:', first_letter_stats(['Hello', 'Python']), sep='\n')

# Task 28: Number of characters
#
# Description:
# Write a function that takes a string and returns a dictionary:
# - 'digits' — the number of digits;
# - 'letters' — the number of letters;
# - 'others' — the number of other characters.

print('-' * 10, 'Task 28: Number of characters', sep='\n')


def char_stats(text):
    result = {'digits': 0, 'letters': 0, 'others': 0}

    for char in text:
        if char.isdigit():
            result['digits'] += 1
        elif char.isalpha():
            result['letters'] += 1
        else:
            result['others'] += 1

    return result


print('Result:', char_stats('123 sd.'))

# Task 29: Word length
#
# Description:
# Write a function that takes a list of words and returns a dictionary where:
# - the key is the word length;
# - the value is a set of words of that length.

print('-' * 10, 'Task 29: Word length', sep='\n')


def group_by_length(words):
    result = {}

    for word in words:
        word_length = len(word)

        if word_length not in result:
            result[word_length] = set()

        result[word_length].add(word)

    return result


print('Result:', group_by_length(['1', '2', '33']))

# Task 30: Dictionaries
#
# Description:
# Given a dictionary containing products and their prices:
# products = {
#     'apple': 25,
#     'banana': 18,
#     'orange': 30,
#     'kiwi': 45,
#     'mango': 60
# }
#
# Create a function price_groups() that returns a dictionary with three groups:
# 'cheap' — products cheaper than 30;
# 'medium' — products from 30 to 50 inclusive;
# 'expensive' — products more expensive than 50.
#
# The values for these keys should be sets containing product names.
#
# Expected result:
# {
#     'cheap': {'apple', 'banana'},
#     'medium': {'orange', 'kiwi'},
#     'expensive': {'mango'}
# }

print('-' * 10, 'Task 30: Dictionaries', sep='\n')

products_dict = {
    'apple': 25,
    'banana': 18,
    'orange': 30,
    'kiwi': 45,
    'mango': 60
}


def price_groups(products):
    result = {'cheap': set(), 'medium': set(), 'expensive': set()}

    for product, price in products.items():
        if price < 30:
            result['cheap'].add(product)
        elif 30 <= price <= 50:
            result['medium'].add(product)
        else:
            result['expensive'].add(product)

    return result


print('Result:', price_groups(products_dict), sep='\n')

# Task 31: Dictionaries
#
# Description:
# Given a dictionary containing students and their grades:
# students = {
#     'Ann': [85, 90, 78],
#     'Bob': [92, 88, 95],
#     'Kate': [70, 75, 68],
#     'Mike': [90, 84, 87]
# }
#
# Write a function student_averages() that returns a new dictionary where:
# - the key is the student's name;
# - the value is their average grade.
#
# Additional condition: round the average grade to 2 decimal places.
#
# Bonus: include only students whose average grade is at least 80.
#
# Expected result:
# {
#     'Ann': 84.33,
#     'Bob': 91.67,
#     'Mike': 87.0
# }

print('-' * 10, 'Task 31: Dictionaries', sep='\n')

students_dict = {
    'Ann': [85, 90, 78],
    'Bob': [92, 88, 95],
    'Kate': [70, 75, 68],
    'Mike': [90, 84, 87]
}


def student_averages(students):
    stud_average_grade = {}

    for name, grades in students.items():
        average_grade = round(sum(grades) / len(grades), 2)

        if average_grade >= 80:
            stud_average_grade[name] = average_grade

    return stud_average_grade


print('Result:', student_averages(students_dict))

# Task 32: Transaction Summary
#
# Description:
# Given a list of transactions:
# transactions = [
#     ('deposit', 500),
#     ('withdraw', 120),
#     ('deposit', 300),
#     ('withdraw', 50),
#     ('deposit', 200),
#     ('withdraw', 100)
# ]
#
# Write a function transaction_summary() that returns a dictionary with three keys:
# - 'total_deposits' — the total amount of all deposits;
# - 'total_withdrawals' — the total amount of all withdrawals;
# - 'balance_change' — the final change in balance: deposits minus withdrawals.
#
# For the given data, the result should be:
# {
#     'total_deposits': 1000,
#     'total_withdrawals': 270,
#     'balance_change': 730
# }
#
# Bonus: add a 'transactions_count' key containing the total number of transactions.

print('-' * 10, 'Task 32: Transaction Summary', sep='\n')

transactions = [
    ('deposit', 500),
    ('withdraw', 120),
    ('deposit', 300),
    ('withdraw', 50),
    ('deposit', 200),
    ('withdraw', 100)
]


def transaction_summary(operations):
    total_deposits = 0
    total_withdrawals = 0
    transactions_count = 0

    for transaction in operations:
        if transaction[0] == 'deposit':
            total_deposits += transaction[1]
        elif transaction[0] == 'withdraw':
            total_withdrawals += transaction[1]

        transactions_count += 1

    balance_change = total_deposits - total_withdrawals

    return {
        'total_deposits': total_deposits,
        'total_withdrawals': total_withdrawals,
        'balance_change': balance_change,
        'transactions_count': transactions_count
    }


print('Result:', transaction_summary(transactions), sep='\n')

# Task 33: Grade Statistics
#
# Description:
# Given a dictionary containing students and their grades:
# students = {
#     'Ann': 85,
#     'Bob': 62,
#     'Kate': 91,
#     'Mike': 74,
#     'John': 48,
#     'Lisa': 91
# }
#
# Write a function grade_statistics() that returns a dictionary with three keys:
# 'highest' — the name of the student with the highest grade;
# 'lowest' — the name of the student with the lowest grade;
# 'average' — the average grade of all students, rounded to 2 decimal places.
#
# For the given data:
# {
#     'highest': 'Kate',
#     'lowest': 'John',
#     'average': 75.17
# }
#
# If multiple students have the same highest or lowest grade, return the first one that appears in the dictionary.
#
# Conditions:
# do not use max();
# do not use min();
# calculate the average yourself using a loop.

print('-' * 10, 'Task 33: Grade Statistics', sep='\n')

students_dict = {
    'Ann': 85,
    'Bob': 62,
    'Kate': 91,
    'Mike': 74,
    'John': 48,
    'Lisa': 91
}


def grade_statistics(students):
    highest = None
    lowest = None
    highest_grade = 0
    lowest_grade = 0
    total = 0

    for name, grade in students.items():
        if highest is None:
            highest = name
            lowest = name
            highest_grade = grade
            lowest_grade = grade

        if grade > highest_grade:
            highest = name
            highest_grade = grade

        if grade < lowest_grade:
            lowest = name
            lowest_grade = grade

        total += grade

    return {'highest': highest,
            'lowest': lowest,
            'average': round(total / len(students), 2)
            }


print('Result:', grade_statistics(students_dict), sep='\n')

# Task 34: Word Frequency
#
# Description:
# Given a string of words, write a function most_frequent_word(text)
# that finds the word that occurs most frequently.
# Return a tuple containing the word and its number of occurrences.
#
# Requirements:
# - do not use .count() or max();
# - ignore letter case, so 'Python' and 'python' are considered the same word;
# - if several words have the same highest frequency, return the one that appeared first in the text;
# - do not modify the original string.
#
# Bonus: also return the number of different words in the text.

print('-' * 10, 'Task 34: Word Frequency', sep='\n')

some_text = 'python code python java code python'


def most_frequent_word(text):
    word_counts = {}

    for word in text.split():
        word = word.lower().strip(',.!?;:')

        word_counts[word] = word_counts.get(word, 0) + 1

    most_popular_word = None
    highest_count = None

    for word, quantity in word_counts.items():
        if highest_count is None:
            most_popular_word = word
            highest_count = quantity
            continue

        if highest_count < quantity:
            most_popular_word = word
            highest_count = quantity

    return most_popular_word, highest_count, len(word_counts)


print('Result:', most_frequent_word(some_text))

# Task 35: Tournament Table
#
# Description:
# Given match results:
# matches = [
#     ('Lions', 'Tigers', 2, 1),
#     ('Bears', 'Lions', 0, 0),
#     ('Tigers', 'Bears', 3, 2)
# ]
#
# Write a function:
# build_table(matches)
#
# Return a dictionary where each key is a team name
# and each value is the number of points earned.
#
# Scoring rules:
# - win -> 3 points;
# - draw -> 1 point for each team;
# - loss -> 0 points.
#
# Expected result:
# {'Lions': 4, 'Tigers': 3, 'Bears': 1}
#
# Conditions:
# - a team may first appear in any match;
# - do not modify the original matches list.
#
# Bonus:
# also return the team with the most points.
# For a tie, return the team that first appeared in matches.

print('-' * 10, 'Task 35: Tournament Table', sep='\n')

matches = [
    ('Lions', 'Tigers', 2, 1),
    ('Bears', 'Lions', 0, 0),
    ('Tigers', 'Bears', 3, 2)
]


def build_table(matches):
    result = {}

    for team_1, team_2, score_1, score_2 in matches:
        if score_1 > score_2:
            result[team_1] = result.get(team_1, 0) + 3
            result[team_2] = result.get(team_2, 0)
        elif score_1 == score_2:
            result[team_1] = result.get(team_1, 0) + 1
            result[team_2] = result.get(team_2, 0) + 1
        else:
            result[team_1] = result.get(team_1, 0)
            result[team_2] = result.get(team_2, 0) + 3

    best_team = max(result, key=result.get)

    return result, best_team


print('Result:', build_table(matches))

# Task 36: Pattern Match
#
# Description:
# Given a pattern and a list of words:
# pattern = 'abba'
# words = ['red', 'blue', 'blue', 'red']
#
# Write a function:
# match_pattern(pattern, words)
#
# Each pattern letter must correspond to exactly one word.
# Equal letters -> equal words.
# Different letters -> different words.
#
# Example:
# a -> 'red'
# b -> 'blue'
# result: True
#
# More examples:
# 'abba', ['red', 'blue', 'blue', 'red'] -> True
# 'abba', ['red', 'blue', 'blue', 'green'] -> False
# 'aaaa', ['red', 'red', 'red', 'red'] -> True
# 'ab', ['red', 'red'] -> False
#
# Conditions:
# - if len(pattern) != len(words), return False;
# - pattern contains only letters;
# - do not modify the original words list.
#
# Bonus:
# if valid, return the mapping dictionary,
# for example: {'a': 'red', 'b': 'blue'}.
# If invalid, return False.

print('-' * 10, 'Task 36: Pattern Match', sep='\n')

pattern = 'abba'
words = ['red', 'blue', 'blue', 'red']


def match_pattern(pattern, words):
    if len(pattern) != len(words):
        return False

    correspondence = {}
    used_words = set()

    for index, char in enumerate(pattern):
        if char not in correspondence and words[index] not in used_words:
            correspondence[char] = words[index]
            used_words.add(words[index])
        elif char in correspondence and correspondence[char] == words[index]:
            continue
        else:
            return False

    return correspondence


print('Result:', match_pattern(pattern, words))

# Task 37: Voting Results
#
# Description:
# Given a list of candidates and votes:
# candidates = ['Anna', 'John', 'Kate']
# votes = [
#     ('user1', 'Anna'),
#     ('user2', 'John'),
#     ('user1', 'Kate'),
#     ('user3', 'Anna')
# ]
#
# Write a function:
# process_votes(candidates, votes)
#
# Each user can have only one active vote.
# If the same user votes again, the new vote replaces the old one.
# Ignore votes for candidates not present in candidates.
#
# Return:
# (results, winner)
#
# Example:
# results = {'Anna': 1, 'John': 1, 'Kate': 1}
# winner = 'Anna'
#
# For equal vote counts, return the candidate that appears
# earlier in candidates.
# Candidates with no votes must still have value 0 in results.
#
# Bonus:
# also return the number of ignored votes.

print('-' * 10, 'Task 37: Voting Results', sep='\n')

candidates = ['Anna', 'John', 'Kate']
votes = [
    ('user1', 'Anna'),
    ('user1', 'Kate'),
    ('user3', 'Anna'),
]


def process_votes(candidates, votes):
    results = {}
    voted = {}
    ignored_votes = 0

    for candidate in candidates:
        results[candidate] = 0

    for user, candidate in votes:
        if candidate in candidates:
            if user not in voted:
                results[candidate] += 1
                voted[user] = candidate
            else:
                results[candidate] += 1
                results[voted[user]] -= 1
                voted[user] = candidate
        else:
            ignored_votes += 1

    winner = max(results, key=results.get)

    return results, winner, ignored_votes


print('Results:', process_votes(candidates, votes), sep='\n')

# Task 38: Log Analyzer
#
# Description:
# Given a list of log entries:
# logs = [
#     'INFO:Anna:login',
#     'ERROR:John:payment',
#     'INFO:Anna:view',
#     'WARNING:Kate:logout',
#     'ERROR:Anna:upload',
#     'invalid log'
# ]
#
# Write a function:
# analyze_logs(logs)
#
# A valid entry has this format:
# LEVEL:USER:ACTION
#
# LEVEL can only be INFO, WARNING, or ERROR.
# Skip invalid entries and count them as errors.
#
# Return a dictionary with the count of each level:
# {'INFO': 2, 'WARNING': 1, 'ERROR': 2}
#
# Also find the user with the most valid log entries.
# For a tie, return the user who appeared first.
#
# Return:
# (levels, most_active_user)
#
# Bonus:
# return the number of invalid entries as the third value.

print('-' * 10, 'Task 38: Log Analyzer', sep='\n')

logs = [
    'INFO:Anna:login',
    'ERROR:John:payment',
    'INFO:Anna:view',
    'WARNING:Kate:logout',
    'ERROR:Anna:upload',
    'invalid log'
]


def analyze_logs(logs):
    allowed_levels = ['INFO', 'WARNING', 'ERROR']
    log_errors = 0
    levels = {}
    users = {}

    for log in logs:
        parts = log.split(':')

        if len(parts) == 3:
            log_level = parts[0]
            user = parts[1]

            if log_level in allowed_levels:
                levels[log_level] = levels.get(log_level, 0) + 1
                users[user] = users.get(user, 0) + 1
            else:
                log_errors += 1

        else:
            log_errors += 1

    most_active_user = max(users, key=users.get) if users else None

    return levels, most_active_user, log_errors


print('Result:', analyze_logs(logs))

# Task 39: Word Index
#
# Description:
# Given a list of words:
# words = ['cat', 'dog', 'cat', 'bird', 'dog', 'cat']
#
# Write a function:
# build_word_index(words)
#
# Create a dictionary where:
# - the key is a word;
# - the value is a list of all indexes
#   where that word appears.
#
# For the example, the result should be:
# {
#     'cat': [0, 2, 5],
#     'dog': [1, 4],
#     'bird': [3]
# }
#
# The comparison is case-sensitive:
# 'Cat' and 'cat' are different words.
#
# Return the created dictionary.
#
# Bonus:
# also find the word that appears most often.
# If several words have the same frequency,
# return the one that appeared first in the original list.
#
# Then return:
# (word_index, most_common_word)
#
# If the list is empty, most_common_word must be None.

print('-' * 10, 'Task 39: Word Index', sep='\n')

words = ['cat', 'dog', 'cat', 'bird', 'dog', 'cat']


def build_word_index(words):
    word_index = {}
    most_common_word = None

    for index, word in enumerate(words):
        word_index.setdefault(word, []).append(index)

    for key, values in word_index.items():
        if most_common_word is None:
            most_common_word = key
            continue

        if len(values) > len(word_index[most_common_word]):
            most_common_word = key

    return word_index, most_common_word


print('Result:', build_word_index(words), sep='\n')

# Task 40: Group Messages
#
# Description:
# Given a list of messages:
# messages = [
#     ('Anna', 'Hello'),
#     ('John', 'Hi'),
#     ('Anna', 'How are you?'),
#     ('Kate', 'Good morning'),
#     ('John', 'Bye')
# ]
#
# Write a function:
# group_messages(messages)
#
# Create a dictionary where:
# - the key is the user's name;
# - the value is a list of all their messages
#   in the original order.
#
# Example:
# {
#     'Anna': ['Hello', 'How are you?'],
#     'John': ['Hi', 'Bye'],
#     'Kate': ['Good morning']
# }
#
# Use setdefault() to create the lists.
#
# Bonus:
# also return the user with the largest
# number of messages.
# For a tie, return the user who appeared first.
#
# If messages is empty, the user must be None.

print('-' * 10, 'Task 40: Group Messages', sep='\n')

messages = [
    ('Anna', 'Hello'),
    ('John', 'Hi'),
    ('Anna', 'How are you?'),
    ('Kate', 'Good morning'),
    ('John', 'Bye')
]


def group_messages(messages):
    result = {}
    most_active = None
    num_messages = None

    if not messages:
        return {}, None

    for user, message in messages:
        result.setdefault(user, []).append(message)

    for user, messages_list in result.items():
        if most_active is None:
            most_active = user
            num_messages = len(messages_list)
            continue

        if len(messages_list) > num_messages:
            most_active = user
            num_messages = len(messages_list)

    return result, most_active


print('Result:\n', group_messages(messages))

# Task 41: Stock Updates
#
# Description:
# Given a stock dictionary and a list of updates:
# stock = {'apple': 10, 'banana': 5, 'milk': 8}
# updates = [
#     ('apple', -3),
#     ('banana', 4),
#     ('milk', -10),
#     ('bread', 5)
# ]
#
# Write a function:
# update_stock(stock, updates)
#
# Each update has this format:
# (product, amount)
#
# Rules:
# - only products already present in stock can be updated;
# - if an update would make the quantity less than 0,
#   ignore that update;
# - count all invalid updates.
#
# Return:
# (updated_stock, invalid_updates)
#
# Do not modify the original stock dictionary.
#
# Bonus:
# return the product with the largest final quantity
# as the third value.
# For a tie, return the product that appeared earlier in stock.

print('-' * 10, 'Task 41: Stock Updates', sep='\n')

stock = {'apple': 10, 'banana': 5, 'milk': 8}

updates = [
    ('apple', -3),
    ('banana', 4),
    ('milk', -10),
    ('bread', 5)
]


def update_stock(stock, updates):
    updated_stock = stock.copy()
    invalid_updates = 0

    for product, value in updates:
        if product in updated_stock and updated_stock[product] + value >= 0:
            updated_stock[product] += value
        else:
            invalid_updates += 1

    most_stocked = max(updated_stock, key=updated_stock.get)

    return updated_stock, invalid_updates, most_stocked


print('Result:', update_stock(stock, updates), sep='\n')

# Task 42: Tag Index
#
# Description:
# Given a list of articles:
# articles = [
#     ('Python Basics', ['python', 'programming', 'python']),
#     ('Web Guide', ['html', 'css', 'programming']),
#     ('Data Tools', ['python', 'data'])
# ]
#
# Write a function:
# build_tag_index(articles)
#
# Create a dictionary where:
# - the key is a tag;
# - the value is a list of article titles using that tag.
#
# Count the same tag only once
# within a single article.
#
# Keep article titles in the same order
# as they appear in the original articles list.
#
# Return the created dictionary.
#
# Bonus:
# also return the tag used by the largest
# number of different articles.
#
# For a tie, keep the tag that appeared first.
# If articles is empty, return ({}, None).

print('-' * 10, 'Task 42: Tag Index', sep='\n')

articles = [
    ('Python Basics', ['python', 'programming', 'python']),
    ('Web Guide', ['html', 'css', 'programming']),
    ('Data Tools', ['python', 'data'])
]


def build_tag_index(articles):
    tag_index = {}
    articles_quantity = None
    popular_tag = None

    for article in articles:
        for tag in article[1]:
            if tag not in tag_index:
                tag_index[tag] = [article[0]]
            elif article[0] not in tag_index[tag]:
                tag_index[tag].append(article[0])

    for tag, titles in tag_index.items():
        if popular_tag is None:
            popular_tag = tag
            articles_quantity = len(titles)
            continue

        if len(titles) > articles_quantity:
            popular_tag = tag
            articles_quantity = len(titles)

    return tag_index, popular_tag


print('Result:', build_tag_index(articles), sep='\n')

# Task 43: Order Statistics
#
# Description:
# Given a list of orders:
# orders = [
#     ('Anna', 120),
#     ('John', 80),
#     ('Anna', 50),
#     ('Kate', 200),
#     ('John', 100)
# ]
#
# Write a function:
# analyze_orders(orders)
#
# Create a dictionary where:
# - the key is the customer's name;
# - the value is their total order amount.
#
# Return:
# (totals, top_customer)
#
# top_customer is the customer with
# the largest total order amount.
#
# For a tie, keep the customer
# who appeared earlier in orders.
#
# Bonus:
# return the number of customers whose
# total order amount is greater than 100.
#
# If orders is empty:
# return ({}, None, 0).

print('-' * 10, 'Task 43: Order Statistics', sep='\n')

orders = [
    ('Anna', 120),
    ('John', 80),
    ('Anna', 50),
    ('Kate', 200),
    ('John', 100)
]


def analyze_orders(orders):
    totals = {}
    buyers = set()
    greater_than_100 = 0

    for name, price in orders:
        totals[name] = totals.get(name, 0) + price

        if totals[name] > 100 and name not in buyers:
            greater_than_100 += 1
            buyers.add(name)

    if totals:
        top_customer = max(totals, key=totals.get)
    else:
        top_customer = None

    return totals, top_customer, greater_than_100


print('Result:', analyze_orders(orders), sep='\n')

# Task 44: Email Domain Statistics
#
# Description:
# Given a list of email addresses:
# emails = [
#     'anna@gmail.com',
#     'john@yahoo.com',
#     'kate@gmail.com',
#     'anna@gmail.com',
#     'alex@outlook.com',
#     'wrong-email'
# ]
#
# Write a function:
# analyze_emails(emails)
#
# A valid email address must:
# - contain exactly one '@' character;
# - have non-empty parts before and after '@'.
#
# Create a dictionary where:
# - the key is a domain;
# - the value is the number of unique email addresses
#   using that domain.
#
# Count the same email address only once.
# Skip invalid addresses and count them separately.
#
# Return:
# (domain_counts, invalid_count)
#
# Bonus:
# return the domain with the largest number
# of unique email addresses as the third value.
# For a tie, keep the domain that appeared first.
# If there are no valid addresses, return None.

print('-' * 10, 'Task 44: Email Domain Statistics', sep='\n')

emails = [
    'anna@gmail.com',
    'john@yahoo.com',
    'kate@gmail.com',
    'anna@gmail.com',
    'alex@outlook.com',
    'wrong-email'
]


def analyze_emails(emails):
    domain_counts = {}
    seen_emails = set()
    popular_domain = None
    invalid_count = 0

    for email in emails:
        email_part = email.split('@')

        if len(email_part) == 2:
            username, domain = email_part

            if username and domain:
                if email not in seen_emails:
                    domain_counts[domain] = domain_counts.get(domain, 0) + 1
                    seen_emails.add(email)
            else:
                invalid_count += 1

        else:
            invalid_count += 1

    if domain_counts:
        popular_domain = max(domain_counts, key=domain_counts.get)

    return domain_counts, invalid_count, popular_domain


print('Result:', analyze_emails(emails), sep='\n')

# Task 92: Server Activity
#
# Description:
# Given a list of user sessions:
# sessions = [
#     ('Anna', 9, 12),
#     ('John', 10, 11),
#     ('Kate', 11, 14),
#     ('Alex', 13, 15),
#     ('Bob', 11, 13)
# ]
#
# Each tuple contains:
# (username, login_time, logout_time).
#
# Create an activity dictionary where:
# - the key is a login or logout time;
# - the value is the number of online users
#   after processing all events at that time.
#
# If login and logout occur at the same time,
# process logout before login.
#
# Find the maximum number of simultaneous online users.
# Implement the program without defining custom functions.
#
# Expected result:
# activity = {9: 1, 10: 2, 11: 3, 12: 2, 13: 2, 14: 1, 15: 0}
# max_online = 3
#
# Bonus: find the earliest time
# when the maximum server activity was reached.

print('-' * 10, 'Task 45: Server Activity', sep='\n')

sessions = [
    ('Anna', 9, 12),
    ('John', 10, 11),
    ('Kate', 11, 14),
    ('Alex', 13, 15),
    ('Bob', 11, 13)
]

activity = {}

for name, time_in, time_out in sessions:
    while time_in != time_out:
        activity[time_in] = activity.get(time_in, 0) + 1
        time_in += 1

        if time_out not in activity:
            activity[time_out] = 0

activity = dict(sorted(activity.items()))

max_online_time = max(activity, key=activity.get)
max_online = activity[max_online_time]

print('Result:', f'Online by hours: {activity}', f'Maximum online time: {max_online_time}',
      f'Maximum online: {max_online}', sep='\n')
