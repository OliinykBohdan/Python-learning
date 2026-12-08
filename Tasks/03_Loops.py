# Task 1: Numbers from 1 to 10
#
# Description:
# Print all numbers from 1 to 10
# using a for loop.

print('-' * 10, 'Task 1: Numbers from 1 to 10', sep='\n')

for i in range(1, 11):
    print(i)

print('Result: done')

# Task 2: Even Numbers
#
# Description:
# Print all even numbers from 1 to 20
# using a for loop.

print('-' * 10, 'Task 2: Even Numbers', sep='\n')

for i in range(1, 21):
    if i % 2 == 0:
        print(i)

print('Result: done')

# Task 3: Sum of Even Numbers
#
# Description:
# Ask the user to enter an integer n.
#
# Calculate the sum of all even numbers
# from 1 to n inclusive.
#
# Use a for loop.
#
# Print the final sum.

print('-' * 10, 'Task 3: Sum of Even Numbers', sep='\n')

n = int(input('Enter a number: '))
total = 0

for i in range(1, n + 1):
    if i % 2 == 0:
        total += i

print(total)
print('Result: done')

# Task 4: Numbers from 10 to 1
#
# Description:
# Print all numbers from 10 to 1
# in reverse order using a while loop.

print('-' * 10, 'Task 4: Numbers from 10 to 1', sep='\n')

number = 10

while number > 0:
    print(number)
    number -= 1

print('Result: done')

# Task 5: Password Check
#
# Description:
# Set a correct password in a variable.
#
# Ask the user to enter a password.
#
# While the entered password is incorrect:
# - ask the user to try again.
#
# When the correct password is entered,
# print 'Access granted'.

print('-' * 10, 'Task 5: Password Check', sep='\n')

passw = '1234'
password = input('Enter your password: ')

while password != passw:
    password = input('Password is incorrect, try again: ')

print('Access granted')

# Task 6: Sum Until Zero
#
# Description:
# Ask the user to enter numbers one by one.
#
# Keep adding the entered numbers to a total
# until the user enters 0.
#
# The value 0 should stop the loop
# and should not be added to the total.
#
# Print the final sum.

print('-' * 10, 'Task 6: Sum Until Zero', sep='\n')

total = 0
num = int(input('Enter a number: '))

while num != 0:
    total += num
    num = int(input('Enter a number: '))

print('Sum of the entered numbers:', total)

# Task 7: Count Vowels
#
# Description:
# Ask the user to enter a word and count how many vowels it contains.
#
# Requirements:
# - use a while loop;
# - check each character one by one;
# - consider a, e, i, o, and u as vowels;
# - increase the counter whenever a vowel is found;
# - print the total number of vowels.
#
# Example:
# word = 'education'
#
# Result:
# Number of vowels: 5

print('-' * 10, 'Task 7: Count Vowels', sep='\n')

word = input('Enter a word: ')
vowels = 'aeiou'

number_vowels = 0
index = 0

while index < len(word):
    if word[index] in vowels:
        number_vowels += 1

    index += 1

print('Number of vowels:', number_vowels)

# Task 8: Remove Numbers
#
# Description:
# Given a string containing letters, spaces, and digits,
# create a new string with all numbers removed.
#
# Requirements:
# - use a while loop;
# - check each character one by one;
# - remove digits from 0 to 9;
# - keep all other characters unchanged;
# - preserve the original order of the remaining characters;
# - do not use .replace() or .isdigit().
#
# Example:
# line = '1Hello 5 Hi775 415'
#
# Result:
# 'Hello  Hi '

print('-' * 10, 'Task 8: Remove Numbers', sep='\n')

line = '1Hello 5 Hi775 415'
clear_line = ''

numbers = '0123456789'
index = 0

while index < len(line):
    if line[index].lower() not in numbers:
        clear_line += line[index]

    index += 1

print('Line:', line, '\nClear line:', clear_line)

# Task 9: Replace Spaces
#
# Description:
# Given a string:
# line = 'Replace all spaces with _.'
#
# Create a new string where every space ' ' is replaced with an underscore '_'.
#
# Requirements:
# - use a while loop;
# - do not use .replace();
# - build the new string character by character;
# - keep all non-space characters unchanged.
#
# Result:
# 'Replace_all_spaces_with__.'

print('-' * 10, 'Task 9: Replace Spaces', sep='\n')

line = 'Replace all spaces with _.'
new_line = ''

index = 0

while index < len(line):
    if line[index] == ' ':
        new_line += '_'
    else:
        new_line += line[index]

    index += 1

print(new_line, '\nResult: done')

# Task 10: Extract Numbers
#
# Description:
# Given a string containing letters, symbols, and digits, create a new string
# that contains only the numbers from the original string.
#
# Requirements:
# - use a while loop;
# - check each character one by one;
# - keep only digits from 0 to 9;
# - preserve the original order of the digits;
# - do not use .isdigit().
#
# Example:
# line = 'ss31317923wrwiiu$62162%#&4242d97ddd32323ffddffh%%*@ds33'
#
# Result:
# '31317923621624242973232333'

print('-' * 10, 'Task 10: Extract Numbers', sep='\n')

line = 'ss31317923wrwiiu$62162%#&4242d97ddd32323ffddffh%%*@ds33'
new_line = ''

numbers = '1234567890'
index = 0

while index < len(line):
    if line[index] in numbers:
        new_line += line[index]

    index += 1

print('Numbers in line:', new_line)

# Task 11: Calendar
#
# Description:
# Given:
# - month — a tuple containing all dates of the month;
# - week_days — a tuple containing the days of the week;
# - first — the weekday on which the first day of the month falls.
#
# Print the calendar for the given month
# in a table-like format.
#
# The first row must contain the weekday names.
# The dates must be aligned under the correct weekdays.
#
# Result:
# M T W T F S S
#     1 2 3 4 5
# 6 7 8 9 10 11 12
# 13 14 15 16 17 18 19
# 20 21 22 23 24 25 26
# 27 28 29 30 31

print('-' * 10, 'Task 11: Calendar', sep='\n')

month = (1, 2, 3, 4, 5, 6, 7,
         8, 9, 10, 11, 12, 13, 14,
         15, 16, 17, 18, 19, 20, 21,
         22, 23, 24, 25, 26, 27, 28,
         29, 30, 31)

week_days = ('Monday', 'Tuesday', 'Wednesday',
             'Thursday', 'Friday', 'Saturday', 'Sunday')
first = 'Wednesday'

day_in_week = 0

while day_in_week < len(week_days):
    print(week_days[day_in_week][0], end='  ')
    day_in_week += 1

print(end='\n')

start_position = week_days.index(first)

print('   ' * start_position, end='')

day_in_month = 0
month_start_day = start_position

while day_in_month < len(month):
    if day_in_month > 8:
        print(month[day_in_month], end=' ')
    else:
        print(month[day_in_month], end='  ')

    if week_days[month_start_day] == 'Sunday':
        print(end='\n')
        month_start_day = -1

    day_in_month += 1
    month_start_day += 1

# Task 12: Strings
#
# Description:
# Ask the user to enter a text.
# Count how many vowels it contains.
#
# Vowels:
# a, e, i, o, u
#
# Ignore letter case.
#
# Example:
# Input:
# Hello World
#
# Result:
# Vowels: 3

print('-' * 10, 'Task 12: Strings', sep='\n')

VOWELS = ('a', 'e', 'i', 'o', 'u')
text = input('Please enter a text: ')

vowels_count = 0

for char in text:
    if char.lower() in VOWELS:
        vowels_count += 1

print(f'There are {vowels_count} vowels in \'{text}\'.')

# Task 13: Number Streak
#
# Description:
# Given a list of numbers:
# some_numbers = [4, 4, 4, 2, 2, 7, 7, 7, 7, 3, 3, 5]
#
# Write a function longest_streak(numbers) that finds the
# longest sequence of identical consecutive numbers.
#
# Return:
# (number, count)
#
# Requirements:
# - do not use max() or count();
# - if several streaks have the same maximum length, return the first one;
# - the list contains at least one number.
#
# Bonus: also return the starting index of the longest streak:
# (7, 4, 5)

print('-' * 10, 'Task 13: Number Streak', sep='\n')

some_numbers = [4, 4, 4, 2, 2, 7, 7, 7, 7, 3, 3, 5]


def longest_streak(numbers):
    current_number = numbers[0]
    streaks = []
    count = 0
    start_index = 0
    index = 0

    for number in numbers:
        if number == current_number:
            count += 1
        else:
            streaks.append((current_number, count, start_index))
            start_index = index
            current_number = number
            count = 1

        index += 1

    streaks.append((current_number, count, start_index))

    result = streaks[0]

    for number in streaks:
        if number[1] > result[1]:
            result = number

    return result


print('Result:', longest_streak(some_numbers))

# Task 14: Compress Sequence
#
# Description:
# Given a list of numbers:
# numbers = [1, 1, 1, 3, 3, 5, 2, 2, 2, 2, 7]
#
# Write a function compress_sequence(numbers) that compresses consecutive identical numbers.
#
# Return a list of tuples:
# [(1, 3), (3, 2), (5, 1), (2, 4), (7, 1)]
#
# Each tuple should contain the number and the number of its consecutive occurrences.
#
# Requirements:
# - do not use .count();
# - identical numbers belong to the same group only when they are consecutive;
# - do not modify the original list;
# - the list contains at least one number.

print('-' * 10, 'Task 14: Compress Sequence', sep='\n')

numbers = [1, 1, 1, 3, 3, 5, 2, 2, 2, 2, 7]


def compress_sequence(numbers):
    result = []
    count = None
    previous_number = None

    for number in numbers:
        if previous_number is None:
            previous_number = number
            count = 1
            continue

        if number == previous_number:
            count += 1
        else:
            result.append((previous_number, count))
            previous_number = number
            count = 1

    result.append((previous_number, count))

    return result


print('Result:', compress_sequence(numbers), sep='\n')

# Task 15: Longest Word Streak
#
# Description:
# Given a string of words, write a function longest_word_streak(text)
# that finds the longest consecutive sequence where each next word is
# strictly longer than the previous one.
#
# Requirements:
# - words are separated by spaces;
# - compare words using their lengths;
# - each next word must be strictly longer;
# - if several sequences have the same maximum length, return the first one;
# - do not use max().
#
# Bonus: also return the number of words in the longest sequence.

print('-' * 10, 'Task 15: Longest Word Streak', sep='\n')

text = 'Python code is very easy to read and really fun to write'


def longest_word_streak(text):
    all_sequences = []
    increasing_sequence = []
    previous_word_length = None
    result = None

    for word in text.split():
        if previous_word_length is None:
            increasing_sequence.append(word)
            previous_word_length = len(word)
            continue

        if len(word) > previous_word_length:
            increasing_sequence.append(word)
            previous_word_length = len(word)
        else:
            all_sequences.append(increasing_sequence)
            increasing_sequence = [word]
            previous_word_length = len(word)

    all_sequences.append(increasing_sequence)

    for sequence in all_sequences:
        if result is None:
            result = sequence
            continue

        if len(result) < len(sequence):
            result = sequence

    return result, len(result)


print('Result:', longest_word_streak(text))

# Task 16: Document Search
#
# Description:
# Given a dictionary of documents:
# documents = {
#     'doc1': 'Python is a programming language',
#     'doc2': 'Java is a popular programming language',
#     'doc3': 'Python is popular among developers',
#     'doc4': 'Learning SQL and databases'
# }
#
# search_query = 'python programming'
#
# Split the search query into individual words.
#
# For each document, count how many distinct
# words from the search query it contains.
#
# Rules:
# - ignore letter case;
# - match whole words, not substrings;
# - repeated words must not increase the score;
# - skip documents with no matches.
#
# Create a list of tuples (document_id, score).
# Sort it by score in descending order.
# For equal scores, preserve the original document order.
#
# Expected result:
# [('doc1', 2), ('doc2', 1), ('doc3', 1)]
#
# Bonus: print the matching percentage
# for each matching document.
#
# Implement the program without defining custom functions.

print('-' * 10, 'Task 16: Document Search', sep='\n')

documents = {
    'doc1': 'Python is a programming language',
    'doc2': 'Java is a popular programming language',
    'doc3': 'Python is popular among developers',
    'doc4': 'Learning SQL and databases'
}

search_query = 'python programming'
search_query_words = set(search_query.lower().split())

counting_matches = []

for document, description in documents.items():
    description = description.lower().split()
    coincidence_counter = 0

    for word in search_query_words:
        if word in description:
            coincidence_counter += 1

    if coincidence_counter > 0:
        match_percentage = round(coincidence_counter * 100 / len(search_query_words), 2)
        counting_matches.append((document, coincidence_counter, match_percentage))

counting_matches.sort(key=lambda item: item[1], reverse=True)

print('Result:', counting_matches)

# Task 17: Meeting Room Scheduler
#
# Description:
# Given a dictionary of meeting rooms:
# rooms = {'Room A': 4, 'Room B': 8, 'Room C': 12}
#
# Each value represents the room's maximum capacity.
#
# Given a list of meetings:
# meetings = [
#     ('Developers', 6),
#     ('Managers', 3),
#     ('Designers', 5),
#     ('Clients', 10)
# ]
#
# Each tuple contains a meeting name
# and the number of participants.
#
# Assign meetings to rooms according to these rules:
# - process meetings in their original order;
# - select the smallest available room
#   that can accommodate all participants;
# - each room can host only one meeting;
# - if no suitable room is available,
#   add the meeting name to the rejected list.
#
# Create an assignments dictionary where the key
# is the meeting name and the value is the room name.
#
# Print assignments and rejected.
# Do not modify the original collections.
#
# Bonus:
# calculate the total number of unused seats
# across all rooms assigned to meetings.

print('-' * 10, 'Task 17: Meeting Room Scheduler', sep='\n')

rooms = {'Room A': 4, 'Room B': 8, 'Room C': 12}
rooms_reserved = set()

meetings = [
    ('Developers', 6),
    ('Managers', 3),
    ('Designers', 5),
    ('Clients', 10)
]

assignments = {}
rejected = []
remaining_spots = 0

sorted_rooms = sorted(rooms.items(), key=lambda item: item[1])

for stakeholders, quantity in meetings:
    for room, capacity in sorted_rooms:
        if capacity >= quantity and room not in rooms_reserved:
            assignments[stakeholders] = room
            remaining_spots += capacity - quantity
            rooms_reserved.add(room)
            break

    if stakeholders not in assignments:
        rejected.append(stakeholders)

print('Result:\n', assignments, rejected, remaining_spots)
