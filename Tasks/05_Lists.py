# Task 1: Print All Elements
#
# Description:
# Given a list of numbers:
# numbers = [1, 2, 3, 4, 5]
#
# Print all elements of the list using a for loop.

print('-' * 10, 'Task 1: Print All Elements', sep='\n')

numbers = [1, 2, 3, 4, 5]

for number in numbers:
    print(number)

print('Result: done')

# Task 2: Sum of List
#
# Description:
# Given a list of numbers:
# numbers = [2, 4, 6, 8]
#
# Find the sum of all elements (without using sum()).

print('-' * 10, 'Task 2: Sum of List', sep='\n')

numbers = [2, 4, 6, 8]
total = 0

for number in numbers:
    total += number

print('Sum of all elements:', total)

# Task 3: Find Maximum
#
# Description:
# Given a list of numbers:
# numbers = [10, 3, 7, 25, 1]
#
# Find the largest number (without using max()).

print('-' * 10, 'Task 3: Find Maximum', sep='\n')

numbers = [10, 3, 7, 25, 1]
largest_number = numbers[0]

for number in numbers:
    if number > largest_number:
        largest_number = number

print('The largest of the number:', largest_number)

# Task 4: Filter Even Numbers
#
# Description:
# Given a list of numbers:
# numbers = [1, 2, 3, 4, 5, 6]
#
# Create a new list with only even numbers.

print('-' * 10, 'Task 4: Filter Even Numbers', sep='\n')

numbers = [1, 2, 3, 4, 5, 6]
numbers_even = []

for number in numbers:
    if number % 2 == 0:
        numbers_even.append(number)

print('Even numbers of the list:', numbers_even)

# Task 5: Count Occurrences
#
# Description:
# Given a list of numbers:
# numbers = [1, 2, 2, 3, 2, 4]
#
# Count how many times the number 2 appears.

print('-' * 10, 'Task 5: Count Occurrences', sep='\n')

numbers = [1, 2, 2, 3, 2, 4]
number2 = 0

for number in numbers:
    if number == 2:
        number2 += 1

print('Number 2 appears of the list:', number2)

# Task 6: Reverse List
#
# Description:
# Given a list of numbers:
# numbers = [1, 2, 3, 4, 5]
#
# Create a new list in reverse order without using reverse() and without slicing [::-1].

print('-' * 10, 'Task 6: Reverse List', sep='\n')

numbers = [1, 2, 3, 4, 5]
reversed_list = []

for number in range (4, -1, -1):
    reversed_list.append(numbers[number])

print('Reversed list:', reversed_list)

# Task 7: Remove Duplicates (keep order)
#
# Description:
# Given a list of numbers:
# numbers = [1, 2, 2, 3, 1, 4]
#
# Remove duplicates, but keep the original order.
#
# Result:
# [1, 2, 3, 4]
#
# hint: do NOT use set() directly

print('-' * 10, 'Task 7: Remove Duplicates (keep order)', sep='\n')

numbers = [1, 2, 2, 3, 1, 4]
numbers_1 = []

for number in numbers:
    if number not in numbers_1:
        numbers_1.append(number)

print('Numbers without duplicates:', numbers_1)

# Task 8: 'Second Largest'
#
# Description:
# Given a list of numbers.
#
# Find the 'Second largest' unique number
# in the list.
#
# Duplicate values must be ignored.
#
# Store the result in a variable
# and print it.
#
# You may use:
# - sort();
# - max() and remove().

print('-' * 10, 'Task 8: \'Second Largest\'', sep='\n')

numbers = [1, 2, 2, 3, 1, 4]

unique_list = list(set(numbers))
unique_list.sort()

second_largest = unique_list[-2]

print('Second largest number:', second_largest)

# Task 9: Reverse List
#
# Description:
# Given a list of numbers:
# numbers = [1, 2, 3, 4, 5]
#
# Create a new list with the elements
# in reverse order using slicing.
#
# Do not modify the original list.
#
# Print the reversed list.

print('-' * 10, 'Task 9: Reverse List', sep='\n')

numbers = [1, 2, 3, 4, 5]
reverse_numbers = numbers[::-1]

print('Reversed numbers:', reverse_numbers)

# Task 10: Extract Middle Part
#
# Description:
# Given a list of numbers:
# numbers_1 = [10, 20, 30, 40, 50, 60]
#
# Get elements from index 1 to index 4 (inclusive of start, exclusive of end).
#
# Result:
# [20, 30, 40, 50]

print('-' * 10, 'Task 10: Extract Middle Part', sep='\n')

numbers_1 = [10, 20, 30, 40, 50, 60]
numbers_2 = numbers_1[1:5]

print('Result:', numbers_2)

# Task 11: Apply Discount
#
# Description:
# Given a list of prices.
#
# Apply a 10% discount to each price
# using a loop.
#
# Store the discounted prices
# in a new list.
#
# Do not modify the original prices list.
#
# Print both the original prices
# and the discounted prices.

print('-' * 10, 'Task 11: Apply Discount', sep='\n')

prices = [2332.25, 24.55, 96.94, 652.54]
discount_prices = []

discount = 10
index = 0

while index < len(prices):
    discount_prices.append(prices[index] - prices[index] * discount / 100)

    index += 1

print('Prices:', prices, '\nDiscount prices:', discount_prices)

# Task 12: List of Prices
#
# Description:
# Given a list of prices collected from a website.
#
# Convert each price to float
# and store the results in a new list.
#
# Skip empty values.
#
# Do not modify the original list.
#
# Print the final list of converted prices....

print('-' * 10, 'Task 12: List of Prices', sep='\n')

scraped_prices = ['100,50', '5,80', '', '', '25,99', '', '17,50', '0,95', '99,00']
normalized_price_list = []

index = 0

while index < len(scraped_prices):
    if scraped_prices[index]:
        normalized_price_list.append(float(scraped_prices[index].replace(',', '.')))

    index += 1

print('Normalized price list:', normalized_price_list)

# Task 13: New Subscribers
#
# Description:
# Given:
# - a list containing the number of new subscribers
#   for each day;
# - a tuple containing the corresponding weekdays.
#
# Print a text-based progress chart
# for all days.
#
# Use '#' symbols to represent the number
# of subscribers relative to the maximum value.
#
# Fill the remaining part of each bar
# with '-' symbols.
#
# Display the actual subscriber count
# at the end of each line.
#
# The longest bar must correspond
# to the maximum subscriber value.

print('-' * 10, 'Task 13: New Subscribers', sep='\n')

subs = [30, 15, 1, 25, 5, 28]
days = ('Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat')

max_day = max(subs)

index = 0

while index < len(days):
    percent = subs[index] * 100 / max_day
    scale = round(20 * percent / 100) * '#' + round(20 * (100 - percent) / 100) * '_'

    print(f'{days[index]}: {scale} ({subs[index]})')

    index += 1

# Task 14: Sorting Codes
#
# Description:
# Given:
# - a list of country codes;
# - a list of product codes.
#
# Group the product codes
# by their corresponding country code.
#
# Then sort the country codes
# and print all matching product codes
# for each country.
#
# Keep product codes grouped
# under the correct country code.
#
# Print the result in this format:
# country_code: product_code product_code ...

print('-' * 10, 'Task 14: Sorting Codes', sep='\n')

country_codes = ['754', '690', '450']

products = ['4506436054267', '7547682958186', '6900626469201',
            '7543817559796', '7544194259711', '6900590565047',
            '6901237511586', '4502714135954', '4500295752923',
            '6901237511587']

for country_code in country_codes:
    print(f'{country_code}: ', end = '')

    for code in products:
        if country_code in code:
            print(code, end=' ')

    print()

print('Result: done')

# Task 15: Sorting Codes
#
# Description:
# Given the same country codes and product codes
# as in the previous task.
#
# Create a new list called categories.
#
# Each element of categories must be a sub-list
# containing all product codes that belong
# to the same country code.
#
# Keep the groups in the same country-code order
# used in the previous task.
#
# Store only product codes inside the sub-lists.
#
# Print the final nested list.

print('-' * 10, 'Task 15: Sorting Codes', sep='\n')

country_codes = ['754', '690', '450']

products = ['4506436054267', '7547682958186', '6900626469201',
            '7543817559796', '7544194259711', '6900590565047',
            '6901237511586', '4502714135954', '4500295752923',
            '6901237511587']

categories = []

for country_code in country_codes:
    category = []

    for code in products:
        if country_code in code:
            category.append(code)

    categories.append(category)

print(categories, '\nResult: done')

# Task 16: List of Countries
#
# Description:
# Given a list of country names
# and a reference list called abbr_list.
#
# Create a new list called normalized_names.
#
# Add each country name to normalized_names
# using the required naming format.
#
# Use abbr_list as a reference
# for countries that should be written
# as abbreviations.
#
# Example normalized names:
# Peru
# Canada
# New Zealand
# USA
#
# Print the final normalized_names list.

print('-' * 10, 'Task 16: List of Countries', sep='\n')

raw_names = ['peru', 'cANADA', 'australia', 'austria',
             'slovenia', 'slovakia', 'sweden', 'switzerland',
             'new zealand', 'uae', 'usa']

normalized_names = []
abbr_list = ['USA', 'UAE', 'GBR']

for name in raw_names:
    if name.upper() in abbr_list:
        normalized_names.append(name.upper())
    else:
        normalized_names.append(name.title())

print(normalized_names, '\nResult: done')

# Task 17: IP Addresses
#
# Description:
# Given a list called raw_data
# containing IP addresses with ports.
#
# Create a new one-dimensional list called ips.
#
# Remove the port from each item
# and keep only the plain IP address.
#
# Do not create nested lists.
#
# Each element of ips must be a string.
#
# Print the final ips list.

print('-' * 10, 'Task 17: IP Addresses', sep='\n')

raw_data = [
    [' 192.168.0.1:8080', ' 10.0.0.5 :22', '172.16.0.3 : 443  '],
    ['  8.8.8.8:53', ' 1.1.1.1 :  80', '  192.168.1.10:  3306'],
    [' 127.0.0.1 :5000', '  10.10.10.10:  8081 ', ' 0.0.0.0:   1234 ']
]

ips_list = []

for ip_list in raw_data:
    for ip in ip_list:
        ips_list.append(ip.split(':')[0].strip())

print(ips_list, '\nResult: done')

# Task 18: Longest Word
#
# Description:
# Given:
# text = 'Python is a powerful programming language'
#
# Find the longest word in the sentence.
#
# Print:
# Longest word: programming
# Length: 11
#
# If there are several words with the same maximum length, print the first one.
#
# Restrictions:
# - Do not use max();
# - do not sort the list;
# - do not use lambda.
#
# Bonus:
# Ignore punctuation marks:
# . , ! ? : ;
#
# Example:
# 'Python is awesome!!!'
# should treat 'awesome!!!' as 'awesome'.

print('-' * 10, 'Task 18: Longest Word', sep='\n')

text = 'Python is a powerful programming language'
text_list = text.split()

longest_word = text_list[0]

for word in text_list:
    word = word.strip('. , ! ? : ;')

    if len(word) > len(longest_word):
        longest_word = word

print(f'Longest word: {longest_word}\n'
      f'Length: {len(longest_word)}')

# Task 19: Lists
#
# Description:
# Given a list of numbers:
# numbers = [4, 7, 2, 9, 1, 6, 8]
#
# Create a new list where every number is replaced with:
# 'even'  - if the number is even
# 'odd'   - if the number is odd
#
# Result:
# ['even', 'odd', 'even', 'odd', 'odd', 'even', 'even']
#
# Restrictions:
# - do not modify the original list;
# - do not use list comprehensions.
#
# Bonus:
# Instead of strings, replace numbers with True (even)
# and False (odd).

print('-' * 10, 'Task 19: Lists', sep='\n')

numbers = [4, 7, 2, 9, 1, 6, 8]
numbers_text = []
numbers_bool = []

for number in numbers:
    if number % 2 == 0:
        numbers_text.append('even')
        numbers_bool.append(True)
    else:
        numbers_text.append('odd')
        numbers_bool.append(False)

print('Result:', numbers_text, numbers_bool, sep='\n')

# Task 20: Lists
#
# Description:
# Given a list of numbers:
# numbers = [4, 7, 2, 9, 4, 7, 1, 9, 8, 2, 5]
#
# Write a function find_duplicates() that returns a set of numbers that appear more than once in the list.
#
# Conditions:
# - do not use set(numbers) to find duplicates;
# - the result must be a set;
# - if there are no duplicates, return an empty set.
#
# For the given list, the result should be:
# {2, 4, 7, 9}

print('-' * 10, 'Task 20: Lists', sep='\n')

numbers = [4, 7, 2, 9, 4, 7, 1, 9, 8, 2, 5]


def find_duplicates(nums):
    result = set()
    all_numbers = []

    for num in nums:
        if num in all_numbers:
            result.add(num)

        all_numbers.append(num)

    return result


print('Result:', find_duplicates(numbers))

# Task 21: First duplicate
#
# Description:
# Given a list of numbers:
# numbers = [4, 7, 2, 4, 9, 7, 2, 8, 4, 9, 1]
#
# Write a function find_first_duplicate() that returns the first number
# that appears for the second time in the list.
#
# For the given list, the result should be:
# 4
#
# Conditions:
# - do not use count();
# - do not use set() to find duplicates;
# - if there are no duplicates, return None.

print('-' * 10, 'Task 21: First duplicate', sep='\n')

list_numbers = [4, 7, 2, 4, 9, 7, 2, 8, 4, 9, 1]


def find_first_duplicate(numbers):
    find_duplicate = []

    for number in numbers:
        if number in find_duplicate:
            return number

        find_duplicate.append(number)

    return None


print('First duplicate:', find_first_duplicate(list_numbers))

# Task 22: Balanced Numbers
#
# Description:
# Given a list of numbers:
# numbers = [4, 7, 2, 9, 4, 7, 2, 9, 5, 4]
#
# Write a function find_balanced_numbers() that returns a set of numbers
# that appear an even number of times in the list.
#
# For the given list:
# - 4 appears 3 times → does not qualify;
# - 7 appears 2 times → qualifies;
# - 2 appears 2 times → qualifies;
# - 9 appears 2 times → qualifies;
# - 5 appears once → does not qualify.
#
# Result:
# {2, 7, 9}
#
# Conditions:
# - do not use Counter;
# - do not use count();
# - the result must be a set.
#
# Bonus: make the function work with any list of numbers.

print('-' * 10, 'Task 22: Balanced Numbers', sep='\n')

some_numbers = [4, 7, 2, 9, 4, 7, 2, 9, 5, 4]


def find_balanced_numbers(numbers):
    count_numbers = {}
    result = set()

    for number in numbers:
        count_numbers[number] = count_numbers.get(number, 0) + 1

    for number, count in count_numbers.items():
        if count % 2 == 0:
            result.add(number)

    return result


print('Result:', find_balanced_numbers(some_numbers))

# Task 23: Consecutive Groups
#
# Description:
# Given a list of numbers:
# numbers = [1, 2, 3, 7, 8, 10, 11, 12, 15]
#
# Write a function find_sequences() that finds sequences of consecutive numbers
# with a step of 1 and returns them as a list of lists.
#
# For the given list, the result should be:
# [
#     [1, 2, 3],
#     [7, 8],
#     [10, 11, 12],
#     [15]
# ]
#
# Conditions:
# - preserve the order of numbers in the list;
# - each sequence must contain all of its consecutive numbers;
# - do not use itertools;
# - do not use groupby.
#
# Bonus: handle duplicates, for example [1, 2, 2, 3, 5], and decide how they should affect the sequences.

print('-' * 10, 'Task 23: Consecutive Groups', sep='\n')

numbers_list = [1, 2, 3, 7, 8, 10, 11, 12, 15]


def find_sequences(numbers):
    result = []
    current_sequence = []
    previous_number = None

    for number in numbers:
        if not current_sequence:
            current_sequence.append(number)
            previous_number = number
            continue

        if previous_number + 1 == number or previous_number == number:
            current_sequence.append(number)
            previous_number = number
        else:
            result.append(current_sequence)
            current_sequence = []
            current_sequence.append(number)
            previous_number = number

    result.append(current_sequence)

    return result


print('Result:', find_sequences(numbers_list))

# Task 24: Seat Reservation
#
# Description:
# Given a list of cinema seats:
# all_seats = [
#     'free', 'free', 'booked', 'free',
#     'booked', 'free', 'free', 'booked',
#     'free', 'free'
# ]
#
# Write a function:
# def reserve_seats(seats, amount):
#     ...
#
# It should find and reserve amount free seats.
#
# The function should:
# - modify the list;
# - return the number of actually reserved seats;
# - if there are not enough free seats, reserve all available seats;
# - if amount <= 0, do nothing.

print('-' * 10, 'Task 24: Seat Reservation', sep='\n')

all_seats = [
    'booked', 'free',
    'booked', 'free', 'free', 'booked',
    'free', 'free'
]


def reserve_seats(seats, amount):
    reserved = 0

    for i, seat in enumerate(seats):
        if seat == 'free':
            seats[i] = 'booked'
            reserved += 1
            amount -= 1

        if amount == 0:
            break

    return reserved


print('Number of booked seats:', reserve_seats(all_seats, 3))

# Task 25: Rising Segment
#
# Description:
# Given a list of numbers:
# numbers = [3, 5, 7, 2, 4, 6, 8, 1, 2]
#
# Write a function:
# longest_rising_segment(numbers)
# that finds the longest consecutive strictly increasing sequence.
#
# For the example above, the longest sequence is:
# [2, 4, 6, 8]
#
# Requirements:
# - do not use max();
# - if several sequences have the same maximum length, return the first one;
# - the list contains at least one number;
# - the sequence continues only when the next number is greater than the previous one.

print('-' * 10, 'Task 25: Rising Segment', sep='\n')

numbers = [3, 5, 7, 2, 4, 6, 8, 1, 2]


def longest_rising_segment(numbers):
    segments = []
    current_segment = []
    previous_number = None

    for number in numbers:
        if not current_segment:
            current_segment.append(number)
            previous_number = number
            continue

        if number > previous_number:
            current_segment.append(number)
            previous_number = number

        else:
            segments.append(current_segment)
            current_segment = []
            current_segment.append(number)
            previous_number = number

    segments.append(current_segment)

    result = segments[0]

    for current_segment in segments:
        if len(result) < len(current_segment):
            result = current_segment

    return result


print('Result:', longest_rising_segment(numbers))

# Task 26: Stable Segment
#
# Description:
# Given a list of numbers, write a function longest_stable_segment(numbers)
# that finds the longest consecutive segment where the difference between
# every two neighboring numbers is not greater than 2.
#
# If several segments have the same maximum length, return the first one.
# Do not use max().
#
# Bonus: also return the starting index of the longest segment.

print('-' * 10, 'Task 26: Stable Segment', sep='\n')

numbers = [10, 12, 11, 13, 18, 17, 16, 20, 21, 20]


def longest_stable_segment(numbers):
    previous_number = None
    first_num_index = None
    segment = []
    segments = []
    result = None

    for index, number in enumerate(numbers):
        if previous_number is None:
            segment.append(number)
            previous_number = number
            first_num_index = index
            continue

        if abs(number - previous_number) <= 2:
            segment.append(number)
            previous_number = number
        else:
            segments.append((segment, first_num_index))
            segment = [number]
            previous_number = number
            first_num_index = index

    segments.append((segment, first_num_index))

    for segment_data in segments:
        if result is None:
            result = segment_data
            continue

        if len(result[0]) < len(segment_data[0]):
            result = segment_data

    return result


print('Result:', longest_stable_segment(numbers))

# Task 27: Closest Pair
#
# Description:
# Given a list of numbers, write a function find_closest_pair(numbers)
# that finds two neighboring elements with the smallest absolute difference.
#
# The function should return a tuple containing the two numbers.
# If several pairs have the same smallest difference, return the first pair.
#
# Requirements: the list contains at least two numbers; do not use min(), max(), sort(), or sorted();
# do not modify the original list.
#
# Bonus: also return the indices of both numbers.

print('-' * 10, 'Task 27: Closest Pair', sep='\n')

numbers = [12, 5, 19, 8, 14, 3, 10]


def find_closest_pair(numbers):
    smallest_difference = abs(numbers[0] - numbers[1])
    first_number = None
    first_index = None
    result = None

    for index, number in enumerate(numbers):
        if first_number is None:
            first_index = index
            first_number = number
            result = (numbers[0], numbers[1], 0, 1)
            continue

        if abs(first_number - number) < smallest_difference:
            result = (first_number, number, first_index, index)
            smallest_difference = abs(first_number - number)
            first_index = index
            first_number = number
        else:
            first_index = index
            first_number = number

    return result


print('Result:', find_closest_pair(numbers))

# Task 28: Longest Alternating Segment
#
# Description:
# Given a list of numbers, write a function longest_alternating_segment(numbers)
# that finds the longest consecutive segment where the direction between neighboring numbers
# continuously alternates between increasing and decreasing.
# Equal neighboring values break the current segment.
# If several longest segments have the same length, return the first one.
# Do not use max().
#
# Bonus: also return the starting index of the segment.

print('-' * 10, 'Task 28: Longest Alternating Segment', sep='\n')

numbers = [4, 7, 3, 8, 5, 6, 9, 2, 10]


def longest_alternating_segment(numbers):
    more_less = None
    previous_number = None
    segment = []
    segments = []

    for index, number in enumerate(numbers):
        if previous_number is None:
            previous_number = number
            segment = ([number], index)
            continue

        if more_less is None:
            if number > previous_number:
                segment[0].append(number)
                more_less = 'less'
                previous_number = number
            elif number < previous_number:
                segment[0].append(number)
                more_less = 'more'
                previous_number = number
            else:
                segments.append(segment)
                segment = ([number], index)
                previous_number = number

            continue

        if number > previous_number and more_less == 'more':
            segment[0].append(number)
            more_less = 'less'
            previous_number = number
        elif number < previous_number and more_less == 'less':
            segment[0].append(number)
            more_less = 'more'
            previous_number = number
        elif number == previous_number:
            segments.append(segment)
            segment = ([number], index)
            more_less = None
        else:
            segments.append(segment)
            segment = ([previous_number, number], index - 1)

            if number > previous_number:
                more_less = 'less'
            else:
                more_less = 'more'

            previous_number = number

    segments.append(segment)

    result = segments[0]

    for nums in segments:
        if len(nums[0]) > len(result[0]):
            result = nums

    return result


print('Result:', longest_alternating_segment(numbers))

# Task 29: Merge Intervals
#
# Description:
# Given a list of intervals, write a function:
# merge_intervals(intervals)
#
# Merge intervals that overlap or touch each other.
#
# Example:
# intervals = [(1, 4), (3, 7), (10, 12), (11, 15), (20, 22)]
# Result:
# [(1, 7), (10, 15), (20, 22)]
#
# Conditions:
# - each tuple has the form (start, end), where start <= end;
# - intervals is already sorted by start;
# - do not modify the original list;
# - do not use sort() or sorted().
#
# Touching intervals must also be merged:
# (2, 5) and (5, 8) -> (2, 8)
#
# Bonus:
# also return the number of merge operations.

print('-' * 10, 'Task 29: Merge Intervals', sep='\n')


intervals = [(1, 4), (3, 7), (10, 12), (11, 15), (20, 22)]

def merge_intervals(intervals):
    previous_interval = None
    count = 0
    result = []

    for interval in intervals:
        if previous_interval is None:
            previous_interval = interval
            continue

        if interval[0] <= previous_interval[1]:
            if interval[1] > previous_interval[1]:
                upper_limit = interval[1]
            else:
                upper_limit = previous_interval[1]

            previous_interval = (previous_interval[0], upper_limit)
            count += 1
        else:
            result.append(previous_interval)
            previous_interval = interval

    result.append(previous_interval)

    return result, count


print('Result:', merge_intervals(intervals))

# Task 30: Pack Boxes
#
# Description:
# Given item weights in loading order:
# weights = [4, 2, 7, 1, 3, 5]
# capacity = 8
#
# Write a function:
# pack_boxes(weights, capacity)
#
# Pack items into boxes while preserving their original order.
# Add an item to the current box if it still fits.
# Otherwise, close that box and start a new one.
#
# Expected result:
# [[4, 2], [7, 1], [3, 5]]
#
# Conditions:
# - do not change the item order;
# - an item cannot be split between boxes;
# - every weight is > 0;
# - capacity > 0;
# - if any weight > capacity, return None;
# - do not modify the original weights list.
#
# Bonus:
# also return the box count and total unused capacity:
# ([[4, 2], [7, 1], [3, 5]], 3, 5)

print('-' * 10, 'Task 30: Pack Boxes', sep='\n')

weights = [4, 2, 7, 1, 3, 5]
capacity = 8


def pack_boxes(weights, capacity):
    if max(weights) > capacity:
        return None

    total_unused = 0
    box_capacity = capacity
    box = []
    result = []

    for item in weights:
        if item <= capacity:
            box.append(item)
            capacity -= item

        else:
            result.append(box)
            total_unused += capacity
            box = [item]
            capacity = box_capacity - item

    result.append(box)
    total_unused += capacity

    return result, len(result), total_unused


print('Result:', pack_boxes(weights, capacity))

# Task 31: Column Statistics
#
# Description:
# Given a rectangular matrix of numbers:
# matrix = [
#     [3, 5, 2],
#     [7, 1, 4],
#     [2, 8, 6]
# ]
#
# Write a function:
# analyze_columns(matrix)
#
# You need to:
# - calculate the sum of each column;
# - find the index of the column with the largest sum.
#
# For the example:
# column sums -> [12, 14, 12]
# the largest sum is at column index 1.
#
# Return:
# (column_sums, best_column_index)
#
# Conditions:
# - matrix is not empty;
# - all rows have the same length;
# - all values are int or float.
#
# Try to use zip().
#
# Bonus:
# return the number of negative values
# in the best column as the third value.

print('-' * 10, 'Task 31: Column Statistics', sep='\n')

matrix = [
    [3, 5, 2],
    [7, 1, 4],
    [2, 8, 6]
]


def analyze_columns(matrix):
    columns = list(zip(*matrix))
    column_sums = []
    best_column_sum = None
    best_column = None
    best_column_index = 0
    negative_nums_count = 0

    for index, column in enumerate(columns):
        column_sum = sum(column)

        if best_column is None:
            best_column = column
            best_column_sum = column_sum
            column_sums.append(column_sum)
            continue

        column_sums.append(column_sum)

        if column_sum > best_column_sum:
            best_column = column
            best_column_sum = column_sum
            best_column_index = index

    for number in best_column:
        if number < 0:
            negative_nums_count += 1

    return column_sums, best_column_index, negative_nums_count


print('Result:', analyze_columns(matrix))

# Task 32: Move List Segment
#
# Description:
# Given a list of elements:
# items = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H']
#
# start = 2
# end = 4
# position = 1
#
# Move a segment of the list to a new position.
#
# Requirements:
# - start is the index of the first element of the segment;
# - end is the index of the last element (inclusive);
# - position is the index at which the segment should begin
#   after removal and reinsertion;
# - preserve the order of elements within the segment;
# - preserve the relative order of the remaining elements.
#
# Expected output:
# ['A', 'C', 'D', 'E', 'B', 'F', 'G', 'H']
#
# Restrictions:
# - modify the original list;
# - do not use custom functions or loops;
# - assume all indices are valid.
#
# Bonus: complete the task without using
# the insert(), append() or extend() methods.

print('-' * 10, 'Task 32: Move List Segment', sep='\n')

items = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H']

start = 2
end = 4
position = 1

segment = items[start : end + 1]
del items[start : end + 1]

items[position:position] = segment

print('Result:', items, sep='\n')
