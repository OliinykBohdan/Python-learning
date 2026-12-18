# Task: Sum of Even Numbers
#
# Description:
# Given a list of numbers:
# numbers = [1, 2, 3, 4, 5, 6]
#
# Create two functions:
# - get_even_numbers(numbers) — returns a new list containing only even numbers;
# - sum_list(numbers) — returns the sum of all elements in the list.
#
# Pass the result of the first function to the second function
# and print the final result.
#
# Requirements:
# - use two separate functions;
# - use return instead of print() inside functions.
#
# Expected output:
# 12

print('-' * 10, 'Task: Sum of Even Numbers', sep='\n')

numbers_list = [1, 2, 3, 4, 5, 6]


def even_numbers(numbers):
    even_number_list = []

    for i in numbers:
        if i % 2 == 0:
            even_number_list.append(i)

    return even_number_list


def sum_numbers(numbers):
    total = 0

    for i in numbers:
        total += i

    return total


print('Result:', sum_numbers(even_numbers(numbers_list)))
