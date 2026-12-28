import math #import used in Task 12

# Task 1: Create Class Person
#
# Description:
# add attributes:
# name
# age
#
# create object
#
# print both values

print('-' * 10, 'Task 1: Create Class Person', sep='\n')


class Person:
    name = None
    age = None


p = Person()
p.name = 'Bohdan'
p.age = 30

print('Name:', p.name)
print('Age:', p.age)

# Task 2: Method Inside Class
#
# Description:
# method greet()
#
# should print:
# Hello, my name is <name>

print('-' * 10, 'Task 2: Method Inside Class', sep='\n')


class Person:
    name = None
    age = None

    def set_name(self, name):
        self.name = name

    def greet(self):
        print(f'Hello, my name is {self.name}')


p = Person()
p.set_name('Bohdan')
p.greet()

# Task 3: Constructor (__init__)
#
# Description:
# initialize name and age via __init__
# create 2 objects with different data
#
# call method from Task 2

print('-' * 10, 'Task 3: Constructor (__init__)', sep='\n')


class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def greet(self):
        print(f'Hello, my name is {self.name}, my age is {self.age}')


p1 = Person('Bohdan', 30)
p2 = Person('Victoria', 30)

p1.greet()
p2.greet()

# Task 4: Update Attributes
#
# Description:
# create method have_birthday()
# increase age by 1
#
# print updated age

print('-' * 10, 'Task 4: Update Attributes', sep='\n')


class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def have_birthday(self):
        self.age += 1
        print(f'Now I am {self.age}')


p = Person('Bohdan', 30)
p.have_birthday()

# Task 5: Shopping Cart Item
#
# Description:
# Create class Product:
# attributes:
# name
# price
# quantity
#
# method:
# total_price()
#
# → returns price * quantity

print('-' * 10, 'Task 5: Shopping Cart Item', sep='\n')


class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def total_price(self):
        return self.price * self.quantity


p = Product('banana', 10, 5)

print(f'Total price: {p.total_price()}')

# Task 6: Class with Multiple Objects
#
# Description:
# create 3 products
# store in list
# loop through list
#
# print total price for each

print('-' * 10, 'Task 6: Class with Multiple Objects', sep='\n')


class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def total_price(self):
        return self.price * self.quantity


p1 = Product('banana', 10, 5)
p2 = Product('apple', 11, 7)
p3 = Product('orange', 15, 6)

cart = [p1, p2, p3]

print('The total price:')
for product in cart:
    print(product.total_price())

# Task 7: Bank Account (Mini Project)
#
# Description:
# Create class BankAccount:
# attribute:
# balance
#
# methods:
# deposit(amount)
# withdraw(amount)
# show_balance()
#
# Rules:
# cannot withdraw more than balance
#
# print message if not enough money

print('-' * 10, 'Task 7: Bank Account (Mini Project)', sep='\n')


class BankAccount:
    def __init__(self, balance):
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            print('Enter a positive number')
        else:
            self.balance += amount

    def withdraw(self, amount):
        if amount > self.balance:
            print('Not enough money')
        elif amount <= 0:
            print('Enter a positive number')
        else:
            self.balance -= amount

    def show_balance(self):
        print('Your balance:', self.balance)


user = BankAccount(110)
user.deposit(10)
user.withdraw(110)
user.show_balance()

# Task 8: Shared variable
#
# Description:
# create class User
#
# add class variable:
# user_count = 0
# increase it each time new object created
#
# print total users

print('-' * 10, 'Task 8: Shared variable', sep='\n')


class User:
    user_count = 0

    def __init__(self, balance):
        self.balance = balance
        User.user_count += 1

    def deposit(self, amount):
        if amount <= 0:
            print('Enter a positive number')
        else:
            self.balance += amount

    def withdraw(self, amount):
        if amount > self.balance:
            print('Not enough money')
        elif amount <= 0:
            print('Enter a positive number')
        else:
            self.balance -= amount


user1 = User(100)
user2 = User(100)
user3 = User(100)

print(User.user_count)

# Task 9: __str__ Method
#
# Description:
# add __str__ to class Person
#
# format:
# Name: Bohdan, Age: 30

print('-' * 10, 'Task 9: __str__ Method', sep='\n')


class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        return f'Hello, my name is {self.name}, my age is {self.age}'


p1 = Person('Bohdan', 30)
p2 = Person('Victoria', 30)

print(p1)
print(p2)

# Task 10: URL Parser
#
# Description:
# Create a URL class.
#
# Parse a URL into:
# - protocol;
# - domain;
# - path.
#
# Implement:
# - get_protocol();
# - get_domain();
# - get_bread_crumbs().
#
# Return None if the protocol or path is missing.

print('-' * 10, 'Task 10: URL Parser', sep='\n')


class URL:
    def __init__(self, url):
        self.url = url

        if '://' in self.url:
            self.protocol, remainder = self.url.split('://', 1)
        else:
            self.protocol = None
            remainder = self.url

        if '/' in remainder:
            self.domain, bread_crumbs = remainder.split('/', 1)
            self.bread_crumbs = '/' + bread_crumbs if bread_crumbs else None
        else:
            self.domain = remainder
            self.bread_crumbs = None

    def get_protocol(self):
        return self.protocol

    def get_domain(self):
        return self.domain

    def get_bread_crumbs(self):
        return self.bread_crumbs


example_url_1 = URL('www.google.com')
example_url_2 = URL('www.google.com/')
example_url_3 = URL('https://www.udemy.com/python-full-course')

print('Protocol:', example_url_1.get_protocol())
print('Protocol:', example_url_2.get_protocol())
print('Protocol:', example_url_3.get_protocol())

print('Domain:', example_url_1.get_domain())
print('Domain:', example_url_2.get_domain())
print('Domain:', example_url_3.get_domain())

print('Bread crumbs:',example_url_1.get_bread_crumbs())
print('Bread crumbs:',example_url_2.get_bread_crumbs())
print('Bread crumbs:',example_url_3.get_bread_crumbs())

# Task 11: URL Objects (continuation of Task 10)
#
# Description:
# Create a list of URL objects from the given list of URL strings.
# Remove all objects that contain bread crumbs (path).
#
# Print:
# - the list of remaining objects;
# - each object using a for loop.
#
# Note:
# The list should contain only URLs without a path.

print('-' * 10, 'Task 11: URL Objects (continuation of Task 10)', sep='\n')

urls = ['https://www.udemy.com/python-full-course',
        'https://www.udemy.com',
        'https://www.google.com',
        'https://www.youtube.com',
        'https://www.youtube.com/shorts',
        'https://www.youtube.com/feed/subscriptions'
        ]

urls_like_obj = []

for url in urls:
    urls_like_obj.append(URL(url))

index = 0

while index < len(urls_like_obj):
    if urls_like_obj[index].get_bread_crumbs():
        del urls_like_obj[index]
    else:
        index += 1

for item in urls_like_obj:
    print(item.url)

print('Result: done')

# Task 12: Area of a rectangle
#
# Description:
# Extend the class using __round__, __ceil__ and __floor__
# An object representing a rectangle must support passing itself
# as an argument to the functions round, math.ceil and math.floor.
# The rectangle’s main characteristic—its area—is used as the property for rounding.
#
# Complete the implementation of the __round__, __ceil__ and __floor__ methods.
#
# When an instance is passed to the corresponding functions round,
# math.ceil and math.floor, the rounded value of the rectangle’s area (area) must be returned.

print('-' * 10, 'Task 12: Area of a rectangle', sep='\n')


class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

    def __round__(self, ndigits):
        return round(self.area(), ndigits)

    def __ceil__(self):
        return math.ceil(self.area())

    def __floor__(self):
        return math.floor(self.area())


rectangle = Rectangle(4.4, 5.1)

print('Rounding of area:', round(rectangle, 1))
print('Rounding the area up:', math.ceil(rectangle))
print('Rounding an area down:', math.floor(rectangle))

# Task 13: Does the text contain spam?
#
# Description:
# Create a Message class with a text attribute and a spam attribute.
# The text of the message is passed to the text attribute when the object is created,
# whilst the spam attribute is initially set to None.
#
# Add the following methods:
# - is_spam – which checks whether the text contains any of the words
# defined as spam criteria, and returns True or False;
# - when the is_spam method is called, in addition to returning True or False,
# the self.spam attribute is set to the corresponding value;
# - and add __len__, which returns the length of the text.

print('-' * 10, 'Task 13: Does the text contain spam?', sep='\n')


class Message:
    def __init__(self, text):
        self.text = text.lower()
        self.spam = None

    def is_spam(self, text_spam):
        for word in text_spam:
            if word in self.text:
                self.spam = True
                return True

        self.spam = False
        return False

    def __len__(self):
        return len(self.text)


some_text = Message('Hello, my friend!')

print('Presence of spam in the text:', some_text.is_spam(('buy', 'sell', 'exchange')))
print('Text length:', len(some_text))

# Task 14: Password checker
#
# Description:
# Create a class called PasswordChecker.
#
# The check method returns True if the password:
# - is at least 8 characters long;
# - contains at least one digit.

print('-' * 10, 'Task 14: Password checker', sep='\n')


class PasswordChecker:
    def __init__(self, password):
        self.password = password

    def check(self):
        digits = '1234567890'

        if len(self.password) < 8:
            return False

        for char in self.password:
            if char in digits:
                return True

        return False


passw = PasswordChecker('dddH2Ioo')

print('Result:', passw.check())

# Task 15: OOP
#
# Description:
# Create a class ShoppingCart that stores products and their quantities.
#
# The object should be created like this:
# cart = ShoppingCart()
#
# Methods:
# - add_item(name, quantity) — adds an item to the cart; if the item already exists, increase its quantity;
# - remove_item(name, quantity) — decreases the quantity of an item;
# - show_cart() — returns a dictionary containing the current contents of the cart.
#
# Conditions:
# - the quantity must be greater than 0;
# - if the item does not exist when removing it — do nothing;
# - if the quantity becomes 0 after removing an item — completely remove the item;
# - the cart state must be stored inside the object.
#
# Example:
# cart.add_item('Apple', 3)
# cart.add_item('Apple', 2)
# cart.add_item('Banana', 4)
#
# cart.remove_item('Apple', 1)
#
# print(cart.show_cart())
#
# Expected result:
# {'Apple': 4, 'Banana': 4}

print('-' * 10, 'Task 15: OOP', sep='\n')


class ShoppingCart:
    def __init__(self):
        self.items = {}

    def add_item(self, name, quantity):
        if quantity <= 0:
            return

        self.items[name] = self.items.get(name, 0) + quantity

    def remove_item(self, name, quantity):
        if quantity <= 0:
            return

        if name not in self.items:
            return

        self.items[name] -= quantity

        if self.items[name] <= 0:
            del self.items[name]

    def show_cart(self):
        return self.items.copy()


cart = ShoppingCart()

cart.add_item('Apple', 3)
cart.add_item('Apple', 2)
cart.add_item('Banana', 4)

cart.remove_item('Apple', 1)

print('Cart:', cart.show_cart(), sep='\n')

# Task 16: Library Book
#
# Description:
# Create a Book class representing a book in a library.
#
# The class should have:
# - title — book title;
# - author — author;
# - is_borrowed — whether the book is currently borrowed.
#
# Methods:
# borrow()
# return_book()
#
# Rules:
# - borrow() can borrow the book only if it is available;
# - if the book is already borrowed, do nothing;
# - return_book() returns the book;
# - if the book is already returned, do nothing.
#
# Also add:
# get_status()
# which returns either 'available' or 'borrowed'.
#
# Bonus: add a borrow_count attribute that tracks how many times the book has been borrowed.

print('-' * 10, 'Task 16: Library Book', sep='\n')


class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_borrowed = False
        self.borrow_count = 0

    def borrow(self):
        if not self.is_borrowed:
            self.is_borrowed = True
            self.borrow_count += 1

    def return_book(self):
        if self.is_borrowed:
            self.is_borrowed = False

    def get_status(self):
        if not self.is_borrowed:
            return f'Book \'{self.title}\' is available.'

        return f'Book \'{self.title}\' is borrowed.'


book = Book('The Witcher: The Last Wish', 'Andrzej Sapkowski')

book.borrow()

print(book.get_status())

# Task 17: Player Score
#
# Description:
# Create a Player class that stores a player's results.
# The class should have name, score, and games attributes. Initially, score and games should be 0.
# Implement add_game(points), reset_score(), and average_score().
#
# Requirements:
# - add_game(points) adds points to the total score and increases the number of games by 1;
# - if points < 0, do nothing;
# - reset_score() resets both score and games;
# - average_score() returns the average score per game;
# - if no games have been played, return 0.
#
# Bonus: add a best_game(points) method and determine what additional
# state the object needs to remember the best result.

print('-' * 10, 'Task 17: Player Score', sep='\n')


class Player:
    def __init__(self, name):
        self.name = name
        self.score = 0
        self.max_score = 0
        self.games = 0

    def add_game(self, points):
        if points < 0:
            return

        self.score += points
        self.games += 1

        if points > self.max_score:
            self.max_score = points

    def reset_score(self):
        self.score = 0
        self.games = 0
        self.max_score = 0

    def average_score(self):
        if self.games == 0:
            return 0

        return self.score / self.games

    def show_result(self):
        return (f'name: {self.name}\n'
                f'number of games: {self.games}\n'
                f'score: {self.score}\n'
                f'max score: {self.max_score}')


player_1 = Player('Alex')

player_1.add_game(5)
player_1.add_game(10)
player_1.add_game(7)

print(player_1.show_result())

# Task 18: Fuel Tank
#
# Description:
# Create a FuelTank class that represents a car's fuel tank.
#
# The class should have capacity and fuel attributes. Initially, fuel should be 0.
# Implement fill(amount), use(amount), and get_percentage().
#
# Requirements:
# - fill(amount) adds fuel;
# - fuel cannot exceed capacity;
# - if too much fuel is added, fill the tank to its maximum capacity;
# - use(amount) consumes fuel;
# - if there is not enough fuel, do nothing;
# - if amount <= 0, fill() and use() should do nothing;
# - get_percentage() returns the current fuel level as a percentage.
#
# Bonus: add a total_used attribute that tracks the total amount of successfully consumed fuel.

print('-' * 10, 'Task 18: Fuel Tank', sep='\n')


class FuelTank:
    def __init__(self, capacity):
        self.capacity = capacity
        self.fuel = 0
        self.total_used = 0

    def fill(self, amount):
        if amount > 0:
            if self.fuel + amount < self.capacity:
                self.fuel += amount
            else:
                self.fuel = self.capacity

    def use(self, amount):
        if amount > 0:
            if self.fuel - amount >= 0:
                self.fuel -= amount
                self.total_used += amount
            else:
                return

    def get_percentage(self):
        return self.fuel * 100 / self.capacity


tank = FuelTank(50)

tank.fill(30)
tank.use(10)

print(f'Current fuel level: {tank.fuel}')
print(f'Current fuel level as a percentage: {tank.get_percentage()} %')

# Task 19: Inventory Item
#
# Description:
# Create an InventoryItem class that represents an item in stock.
# The class should store name, price, and quantity.
# Implement add_stock(amount), sell(amount), and get_total_value().
#
# Requirements:
# - add_stock(amount) increases the quantity;
# - if amount <= 0, do nothing;
# - sell(amount) decreases the quantity;
# - an item cannot be sold if there is not enough stock;
# - an unsuccessful sale should not change the object;
# - get_total_value() returns price * quantity.
#
# Bonus: add a total_sold attribute that tracks the total number of successfully sold units.

print('-' * 10, 'Task 19: Inventory Item', sep='\n')


class InventoryItem:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity
        self.total_sold = 0

    def add_stock(self, amount):
        if amount > 0:
            self.quantity += amount

    def sell(self, amount):
        if amount > 0 and amount <= self.quantity:
            self.quantity -= amount
            self.total_sold += amount

    def get_total_value(self):
        return self.price * self.quantity


item = InventoryItem('Keyboard', 50, 10)

item.add_stock(3)
item.sell(7)

print('The total value of the remaining goods:', item.get_total_value())

# Task 20: Shopping Wallet
#
# Description:
# Create a Wallet class that represents an electronic wallet.
# The class should store the owner's name and current balance.
# Implement deposit(amount), withdraw(amount), and transfer(other_wallet, amount).
#
# Requirements:
# - deposit(amount) adds money to the balance;
# - if amount <= 0, do nothing;
# - withdraw(amount) removes money from the balance;
# - do not allow the balance to become negative;
# - withdrawing the entire balance is allowed;
# - transfer(other_wallet, amount) transfers money from the current wallet to another wallet;
# - a transfer is successful only if the amount is positive and there is enough money;
# - an unsuccessful transfer must not change either wallet.
#
# Bonus: add a transaction_count attribute that tracks
# the number of successful operations for each wallet.

print('-' * 10, 'Task 20: Shopping Wallet', sep='\n')


class Wallet:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance
        self.transaction_count = 0

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            self.transaction_count += 1

    def withdraw(self, amount):
        if 0 < amount <= self.balance:
            self.balance -= amount
            self.transaction_count += 1

    def transfer(self, other_wallet, amount):
        if 0 < amount <= self.balance:
            self.balance -= amount
            other_wallet.balance += amount

            self.transaction_count += 1
            other_wallet.transaction_count += 1


wallet_1 = Wallet('Alex', 100)
wallet_2 = Wallet('John', 50)

wallet_1.transfer(wallet_2, 30)

print(f'{wallet_1.name} balance: {wallet_1.balance}')
print(f'{wallet_2.name} balance: {wallet_2.balance}')

# Task 21: Parking Lot
#
# Description:
# Create a ParkingLot class that represents a small parking lot.
#
# The class should store its capacity and a list of currently parked cars.
#
# Implement park(car_number), leave(car_number), and free_spaces().
#
# Requirements:
# - park(car_number) adds a car to the parking lot;
# - do not allow more cars than the parking capacity;
# - the same car number cannot be parked twice;
# - leave(car_number) removes the specified car;
# - if the car is not parked, do nothing;
# - free_spaces() returns the number of available parking spaces.
#
# Bonus: add a total_parked attribute that tracks the total number of successful parking operations.

print('-' * 10, 'Task 21: Parking Lot', sep='\n')


class ParkingLot:
    def __init__(self, capacity):
        self.capacity = capacity
        self.cars = []
        self.total_parked = 0

    def park(self, car_number):
        if self.capacity > len(self.cars) and car_number not in self.cars:
            self.cars.append(car_number)
            self.total_parked += 1

    def leave(self, car_number):
        if car_number in self.cars:
            self.cars.remove(car_number)

    def free_spaces(self):
        return self.capacity - len(self.cars)


parking = ParkingLot(3)

parking.park('AA1234BB')
parking.park('BC5678CD')

print('Free spaces:', parking.free_spaces())

parking.leave('AA1234BB')

print('Free spaces:', parking.free_spaces())

# Task 22: Course Progress
#
# Description:
# Create a Course class that tracks a student's progress through a course.
#
# The class should store name, total_lessons, and completed_lessons.
# Initially, completed_lessons should be 0.
# Implement complete_lesson(), reset_progress(), and get_progress().
#
# Requirements: complete_lesson() increases the number of completed lessons
# by one but cannot exceed total_lessons; reset_progress() resets the progress to zero;
# get_progress() returns the completion percentage.
#
# Bonus: add a complete_multiple(amount) method that completes several lessons at once.
# Ignore non-positive values and never allow completed_lessons to exceed total_lessons.

print('-' * 10, 'Task 22: Course Progress', sep='\n')


class Course:
    def __init__(self, name, total_lessons):
        self.name = name
        self.total_lessons = total_lessons
        self.completed_lessons = 0

    def complete_lesson(self):
        if self.completed_lessons < self.total_lessons:
            self.completed_lessons += 1

    def reset_progress(self):
        self.completed_lessons = 0

    def get_progress(self):
        return self.completed_lessons * 100 / self.total_lessons

    def complete_multiple(self, amount):
        if amount > 0:
            if self.completed_lessons + amount <= self.total_lessons:
                self.completed_lessons += amount
            else:
                self.completed_lessons = self.total_lessons


course = Course('Python Basics', 5)

course.complete_lesson()
course.complete_lesson()
course.complete_multiple(3)

print('Completed lessons:', course.completed_lessons)
print(f'Completion percentage: {course.get_progress()}%')

# Task 23: Battery
#
# Description:
# Create a Battery class that represents a device battery.
# The battery should initially be fully charged.
#
# Implement use(amount), charge_battery(amount), and get_percentage().
#
# Requirements:
# - use(amount) decreases the current charge;
# - ignore non-positive amounts;
# - do not allow the charge to become negative;
# - using the entire remaining charge is allowed;
# - charge_battery(amount) increases the charge;
# - the charge cannot exceed the battery capacity;
# - get_percentage() returns the current charge level as a percentage.
#
# Bonus: add a total_used attribute that tracks the total amount of successfully used charge.

print('-' * 10, 'Task 23: Battery', sep='\n')


class Battery:
    def __init__(self, capacity):
        self.capacity = capacity
        self.charge = self.capacity
        self.total_used = 0

    def use(self, amount):
        if amount > 0:
            if self.charge - amount >= 0:
                self.charge -= amount
                self.total_used += amount

    def charge_battery(self, amount):
        if amount > 0:
            if self.charge + amount <= self.capacity:
                self.charge += amount
            else:
                self.charge = self.capacity

    def get_percentage(self):
        return self.charge * 100 / self.capacity


battery = Battery(100)

battery.use(30)
battery.charge_battery(10)

print(f'Battery level: {battery.get_percentage()}%')

# Task 24: Elevator
#
# Description:
# Create an Elevator class that represents an elevator in a building.
# The elevator starts on floor 1.
#
# Implement move_to(floor). A valid floor must be between 1 and max_floor.
# Invalid moves and moves to the current floor should do nothing.
#
# The total_moves attribute must track the total number of floors traveled,
# not the number of method calls.
# Also implement get_current_floor() to return the current floor.
#
# Bonus: add return_to_first_floor(), which returns the elevator to floor 1 and
# correctly updates total_moves.

print('-' * 10, 'Task 24: Elevator', sep='\n')


class Elevator:
    def __init__(self, max_floor):
        self.max_floor = max_floor
        self.current_floor = 1
        self.total_moves = 0

    def move_to(self, floor):
        if self.max_floor >= floor > 0 and floor != self.current_floor:
            self.total_moves += abs(floor - self.current_floor)
            self.current_floor = floor

    def return_to_first_floor(self):
        if self.current_floor != 1:
            self.total_moves += abs(1 - self.current_floor)
            self.current_floor = 1

    def get_current_floor(self):
        return self.current_floor


elevator = Elevator(10)

elevator.move_to(5)
elevator.move_to(2)

print('Current floor:', elevator.get_current_floor())
print('Total floors covered:', elevator.total_moves)

# Task 25: Playlist
#
# Description:
# Create a Playlist class that manages a collection of songs.
# The class should store name, songs, and current_index.
# Implement add_song(song), remove_song(song), play(), next_song(), and previous_song().
# Do not allow duplicate songs. play() should start with the first song if playback has not started yet.
# next_song() and previous_song() should cycle through the playlist,
# moving from the last song to the first and vice versa.
# When a song is removed, make sure current_index remains valid.
#
# Bonus: implement current_position() that returns the current position and total number
# of songs as a tuple such as (2, 5). If there is no current song, return None.

print('-' * 10, 'Task 25: Playlist', sep='\n')


class Playlist:
    def __init__(self, name):
        self.name = name
        self.songs = []
        self.current_index = None

    def add_song(self, song):
        if song not in self.songs:
            self.songs.append(song)

    def remove_song(self, song):
        if song not in self.songs:
            return

        removed_index = self.songs.index(song)
        self.songs.remove(song)

        if not self.songs:
            self.current_index = None
            return

        if self.current_index is None:
            return

        if removed_index < self.current_index:
            self.current_index -= 1
        elif self.current_index >= len(self.songs):
            self.current_index = 0

    def play(self):
        if not self.songs:
            return None

        if self.current_index is None:
            self.current_index = 0

        return self.songs[self.current_index]

    def next_song(self):
        if not self.songs:
            return None

        if self.current_index is None:
            self.current_index = 0
            return self.songs[self.current_index]

        if self.current_index + 1 == len(self.songs):
            self.current_index = 0
        else:
            self.current_index += 1

        return self.songs[self.current_index]

    def previous_song(self):
        if not self.songs:
            return None

        if self.current_index is None:
            self.current_index = 0
            return self.songs[self.current_index]

        if self.current_index == 0:
            self.current_index = len(self.songs) - 1
        else:
            self.current_index -= 1

        return self.songs[self.current_index]

    def current_position(self):
        if not self.songs or self.current_index is None:
            return None

        return self.current_index + 1, len(self.songs)

playlist = Playlist('Favorites')

playlist.add_song('Numb')
playlist.add_song('In the End')
playlist.add_song('Faint')

print('Song is playing right now:', playlist.play())
print('Song is playing right now:', playlist.next_song())

# Task 26: Vending Machine
#
# Description:
# Create a VendingMachine class that stores a product name, price, quantity,
# current customer balance, and total number of sold items.
# Implement insert_money(amount), buy(), and return_money().
# A purchase succeeds only when the machine has stock and the customer has enough money.
# return_money() should return the remaining balance and reset it to zero.
#
# Bonus: implement buy_multiple(amount). The entire requested amount must be purchasable;
# otherwise, nothing should change.

print('-' * 10, 'Task 26: Vending Machine', sep='\n')


class VendingMachine:
    def __init__(self, product, price, quantity):
        self.product = product
        self.price = price
        self.quantity = quantity
        self.balance = 0
        self.total_sold = 0

    def insert_money(self, amount):
        if amount > 0:
            self.balance += amount

    def buy(self):
        if self.quantity > 0 and self.balance - self.price >= 0:
            self.quantity -= 1
            self.balance -= self.price
            self.total_sold += 1

    def return_money(self):
        balance = self.balance
        self.balance = 0
        return balance

    def buy_multiple(self, amount):
        if self.quantity >= amount > 0 and self.balance >= self.price * amount:
            self.quantity -= amount
            self.balance -= self.price * amount
            self.total_sold += amount


machine = VendingMachine('Water', 25, 4)

machine.insert_money(60)

machine.buy()
machine.buy()
print('Balance returned:', machine.return_money())
print('Balance:', machine.balance)

# Task 27: Delivery Queue
#
# Description:
# Create a DeliveryQueue class that manages delivery orders.
# The class stores orders in an orders list. Each order is
# a dictionary containing id, address, and priority.
#
# Implement add_order(order_id, address, priority=False). Order IDs must be unique.
# Implement get_next_order(). It must remove and return the earliest-added
# priority order. If there are no priority orders, it must remove and
# return the earliest-added normal order. Return None if the queue is empty.
#
# Implement cancel_order(order_id) to remove an order with
# the specified ID. If it does not exist, nothing should change.
#
# Do not use sort() or sorted().
#
# Bonus: implement move_to_priority(order_id). It changes the specified order's
# priority from False to True without changing its position in the orders list.

print('-' * 10, 'Task 27: Delivery Queue', sep='\n')


class DeliveryQueue:
    def __init__(self):
        self.orders = []

    def add_order(self, order_id, address, priority=False):
        for order in self.orders:
            if order['id'] == order_id:
                return

        self.orders.append({'id': order_id,
                 'address': address,
                 'priority': priority
        })

    def get_next_order(self):
        if not self.orders:
            return

        for index, order in enumerate(self.orders):
            if order['priority']:
                return self.orders.pop(index)

        return self.orders.pop(0)

    def cancel_order(self, order_id):
        for index, order in enumerate(self.orders):
            if order['id'] == order_id:
                self.orders.pop(index)
                return

    def move_to_priority(self, order_id):
        for order in self.orders:
            if order['id'] == order_id:
                order['priority'] = True


queue = DeliveryQueue()

queue.add_order(101, 'Green Street 12')
queue.add_order(102, 'River Road 5', True)
queue.add_order(103, 'Park Avenue 8')

print('Next order:', queue.get_next_order(), sep='\n')
print('Orders in the queue:', queue.orders, sep='\n')

# Task 28: Text Editor Undo
#
# Description: Create a TextEditor class with text and history.
# write(new_text) appends text and saves the previous state.
# undo() restores the previous state.
# clear() clears the text but also saves the previous state.
#
# If there is nothing to undo, do nothing.
#
# Bonus: add get_history_size() that returns the number of available undo operations.

print('-' * 10, 'Task 28: Text Editor Undo', sep='\n')


class TextEditor:
    def __init__(self):
        self.text = ''
        self.history = []

    def write(self, new_text):
        self.history.append(self.text)
        self.text += new_text

    def undo(self):
        if self.history:
            self.text = self.history.pop()

    def clear(self):
        self.history.append(self.text)
        self.text = ''

    def get_history_size(self):
        return len(self.history)

some_text = TextEditor()

some_text.write('110')
some_text.write(' 010')

print('Text:', some_text.text)

# Task 29: Quiz Session
#
# Description:
# Create a QuizSession class.
#
# Attributes:
# questions
# current_index
# score
# finished
#
# questions is provided when the object is created.
#
# Example:
# questions = [
#     {'question': '2 + 2?', 'answer': '4'},
#     {'question': 'Capital of France?', 'answer': 'Paris'},
#     {'question': '5 * 3?', 'answer': '15'}
# ]
#
# Initial state:
# current_index = 0
# score = 0
# finished = False
#
# Methods:
# get_question()
# answer(user_answer)
# skip()
# get_result()
#
# Rules:
# get_question()
# - returns the current question text;
# - returns None if the quiz is finished.
#
# answer(user_answer)
# - checks the answer to the current question;
# - increases score by 1 if correct;
# - moves to the next question;
# - after the last question, finished becomes True.
#
# skip()
# - skips the current question without changing score;
# - moves to the next question;
# - after the last question, finished becomes True.
#
# get_result()
# - returns:
# (score, total_questions)
#
# Bonus:
# add an answered_count attribute.
# It counts only questions processed with answer().
# skip() must not increase answered_count.

print('-' * 10, 'Task 29: Quiz Session', sep='\n')


class QuizSession:
    def __init__(self, questions):
        self.questions = questions
        self.current_index = 0
        self.score = 0
        self.finished = not self.questions
        self.answered_count = 0

    def get_question(self):
        if self.finished:
            return

        return self.questions[self.current_index]['question']

    def answer(self, user_answer):
        if self.finished:
            return

        if str(user_answer) == self.questions[self.current_index]['answer']:
            self.score += 1

        self.answered_count += 1
        self.current_index += 1

        if self.current_index == len(self.questions):
            self.finished = True

    def skip(self):
        if self.finished:
            return

        self.current_index += 1

        if self.current_index == len(self.questions):
            self.finished = True

    def get_result(self):
        return self.score, len(self.questions)


quiz = QuizSession([
    {'question': '2 + 2?', 'answer': '4'},
    {'question': 'Capital of France?', 'answer': 'Paris'},
    {'question': '5 * 3?', 'answer': '15'}
])

print(quiz.get_question())
quiz.answer(4)

print(quiz.get_question())
quiz.answer('Paris')

print(quiz.get_question())
quiz.answer('15')

print('(Correct answers, total questions):', quiz.get_result())

# Task 30: Support Ticket
#
# Description:
# Create a SupportTicket class.
#
# Constructor arguments:
# title, description
#
# Attributes:
# title, description, status, messages
#
# Initial state:
# status = 'open'
# messages = []
#
# Methods:
# add_message(message)       — add a message unless the ticket is closed;
# start_work()               — change 'open' -> 'in_progress';
# close()                    — change 'in_progress' -> 'closed';
# reopen()                   — change 'closed' -> 'open';
# get_status()               — return the current status.
#
# Invalid status transitions must do nothing.
# For example, 'open' cannot change directly to 'closed'.
#
# Bonus:
# add resolved_count.
# Increase it by 1 every time close() successfully changes
# the ticket from 'in_progress' to 'closed'.

print('-' * 10, 'Task 30: Support Ticket', sep='\n')


class SupportTicket:
    def __init__(self, title, description):
        self.title = title
        self.description = description
        self.status = 'open'
        self.messages = []
        self.resolved_count = 0

    def add_message(self, message):
        if message and self.status != 'closed':
            self.messages.append(message)

    def start_work(self):
        if self.status == 'open':
            self.status = 'in_progress'

    def close(self):
        if self.status == 'in_progress':
            self.status = 'closed'
            self.resolved_count += 1

    def reopen(self):
        if self.status == 'closed':
            self.status = 'open'

    def get_status(self):
        return self.status


ticket = SupportTicket('Error', 'Fatal error 404')

print('Status:', ticket.get_status())

# Task 31: Download
#
# Description:
# Create a Download class.
#
# Constructor arguments:
# filename, size
#
# Attributes:
# filename, size, downloaded, status
#
# Initial state:
# downloaded = 0
# status = 'waiting'
#
# Methods:
# start()          — change 'waiting' -> 'downloading';
# add_progress(amount) — add progress only while downloading;
# pause()          — change 'downloading' -> 'paused';
# resume()         — change 'paused' -> 'downloading';
# get_percentage() — return the download percentage.
#
# downloaded must never exceed size.
# When downloaded reaches size,
# status automatically becomes 'completed'.
# A completed download cannot be changed.
# amount <= 0 must do nothing.
#
# Bonus:
# add cancel(), which changes any unfinished download
# to 'cancelled'. A cancelled download cannot be changed.

print('-' * 10, 'Task 31: Download', sep='\n')


class Download:
    def __init__(self, filename, size):
        self.filename = filename
        self.size = size
        self.downloaded = 0
        self.status = 'waiting'

    def start(self):
        if self.status == 'waiting':
            self.status = 'downloading'

    def add_progress(self, amount):
        if amount <= 0 or self.status != 'downloading':
            return

        self.downloaded += amount

        if self.downloaded >= self.size:
            self.downloaded = self.size
            self.status = 'completed'

    def pause(self):
        if self.status == 'downloading':
            self.status = 'paused'

    def resume(self):
        if self.status == 'paused':
            self.status = 'downloading'

    def cancel(self):
        if self.status != 'completed':
            self.status = 'cancelled'

    def get_percentage(self):
        return self.downloaded * 100 / self.size


download = Download('file', 100)

print('Status:', download.status)

# Task 32: Auction
#
# Description:
# Create an Auction class.
#
# The constructor receives item_name.
#
# Attributes:
# item_name
# bids = {}
# closed = False
#
# place_bid(user, amount):
# - works only while the auction is open;
# - amount must be > 0;
# - add a new user to bids;
# - if the user already has a bid, replace it only
#   when the new amount is higher.
#
# get_leader():
# - return (user, amount) with the highest bid;
# - return None if there are no bids;
# - for equal highest bids, return the user who
#   reached that amount first.
#
# close() changes closed to True.
# No new bids are accepted after closing.
#
# Bonus:
# add get_bid_count(), which returns the number
# of different users who have placed a bid.

print('-' * 10, 'Task 32: Auction', sep='\n')


class Auction:
    def __init__(self, item_name):
        self.item_name = item_name
        self.bids = {}
        self.closed = False
        self.first_max_bid = None

    def place_bid(self, user, amount):
        if not self.closed and amount > 0:
            if self.first_max_bid is None:
                self.first_max_bid = (user, amount)

            if self.first_max_bid[1] < amount:
                self.first_max_bid = (user, amount)

            if user in self.bids and amount > self.bids[user]:
                self.bids[user] = amount
                return
            elif user in self.bids and amount <= self.bids[user]:
                return

            self.bids[user] = amount

    def get_leader(self):
        if not self.bids:
            return

        return self.first_max_bid

    def close(self):
        if not self.closed:
            self.closed = True

    def get_bid_count(self):
        return len(self.bids)


item = Auction('PC')

item.place_bid('John', 10)
item.place_bid('Jack', 15)
item.place_bid('John', 16)
item.place_bid('Jack', 16)

print('Leader:', item.get_leader())

# Task 33: Grid Robot
#
# Description:
# Create a GridRobot class.
#
# Constructor arguments:
# width, height
#
# The robot starts at:
# x = 0
# y = 0
#
# Methods:
# move_up()
# move_down()
# move_left()
# move_right()
# get_position()
#
# Grid coordinates are:
# x: from 0 to width - 1
# y: from 0 to height - 1
#
# If a move would leave the grid,
# the robot must stay in its current position.
#
# get_position() returns:
# (x, y)
#
# Bonus:
# add moves_count that counts only
# successful robot movements.

print('-' * 10, 'Task 33: Grid Robot', sep='\n')


class GridRobot:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.x = 0
        self.y = 0
        self.moves_count = 0

    def move_up(self):
        if self.y + 1 < self.height:
            self.y += 1
            self.moves_count += 1

    def move_down(self):
        if self.y - 1 >= 0:
            self.y -= 1
            self.moves_count += 1

    def move_left(self):
        if self.x - 1 >= 0:
            self.x -= 1
            self.moves_count += 1

    def move_right(self):
        if self.x + 1 < self.width:
            self.x += 1
            self.moves_count += 1

    def get_position(self):
        return self.x, self.y


robot = GridRobot(3, 2)

robot.move_down()
robot.move_up()
robot.move_right()

print('Current coordinates:', robot.get_position(),
      '\nNumber of successful steps:', robot.moves_count)

# Task 34: Conference Registration
#
# Description:
# Create a Conference class.
#
# The constructor receives section capacities:
# capacities = {'Python': 2, 'Web': 3, 'AI': 1}
#
# Attributes:
# capacities
# participants = {}
# Format: {'Anna': {'Python', 'Web'}, 'John': {'AI'}}
#
# add_participant(name) — add a participant with an empty set.
# If the name already exists, do nothing.
#
# register(name, section) — register a participant for a section.
# Return False if the participant does not exist.
# Raise ValueError if the section does not exist.
# Return False if already registered or the section is full.
# Return True after a successful registration.
#
# cancel(name, section) — cancel a registration.
# Return False if it does not exist, otherwise True.
#
# get_available_sections() — return a list of sections
# that still have at least one free place.
#
# Bonus:
# get_participant(name) returns a new list of their sections.
# Return None if the participant does not exist.

print('-' * 10, 'Task 34: Conference Registration', sep='\n')


class Conference:
    def __init__(self, capacities):
        self.capacities = capacities
        self.participants = {}

    def add_participant(self, name):
        if name not in self.participants:
            self.participants[name] = set()

    def register(self, name, section):
        if name not in self.participants:
            return False

        if section not in self.capacities:
            raise ValueError

        if section in self.participants[name] or self.capacities[section] <= 0:
            return False

        self.participants[name].add(section)
        self.capacities[section] -= 1
        return True

    def cancel(self, name, section):
        if name not in self.participants or section not in self.participants[name]:
            return False

        self.participants[name].remove(section)
        self.capacities[section] += 1
        return True

    def get_available_sections(self):
        available_sections = []

        for section, quantity in self.capacities.items():
            if quantity > 0:
                available_sections.append(section)

        return available_sections

    def get_participant(self, name):
        if name not in self.participants:
            return

        return list(self.participants[name])


capacities = Conference({'Python': 2, 'Web': 3, 'AI': 1})

print('Available sections:', capacities.get_available_sections())

# Task 35: Team Skills
#
# Description:
# Create a TeamSkills class.
#
# Attribute:
# members = {}
# Format:
# {'Anna': {'Python', 'SQL'}, 'John': {'Python', 'Git'}}
#
# Methods:
# add_member(name, skills) — add a member and their skills.
# skills is provided as a list but must be stored as a set.
# If the name already exists, do nothing.
#
# add_skill(name, skill) — add a skill to an existing member.
# Return False if the member does not exist, otherwise True.
#
# remove_skill(name, skill) — remove a skill.
# Return False if the member or skill does not exist.
#
# find_by_skill(skill) — return a list of all members
# with that skill, preserving member insertion order.
#
# can_handle(name, required_skills) — return True if the member
# has every skill from required_skills.
# Return False if the member does not exist.
#
# Bonus:
# common_skills() returns a set of skills shared by all members.
# Return an empty set if there are no members.

print('-' * 10, 'Task 35: Team Skills', sep='\n')


class TeamSkills:
    def __init__(self):
        self.members = {}

    def add_member(self, name, skills):
        if name not in self.members:
            self.members[name] = set(skills)

    def add_skill(self, name, skill):
        if name in self.members:
            self.members[name].add(skill)
            return True

        return False

    def remove_skill(self, name, skill):
        if name in self.members and skill in self.members[name]:
            self.members[name].remove(skill)
            return True

        return False

    def find_by_skill(self, skill):
        skill_in_members = []

        for member, skills in self.members.items():
            if skill in skills:
                skill_in_members.append(member)

        return skill_in_members

    def can_handle(self, name, required_skills):
        if name not in self.members:
            return False

        return set(required_skills).issubset(self.members[name])

    def common_skills(self):
        if not self.members:
            return set()

        shared_all = None

        for skills in self.members.values():
            if shared_all is None:
                shared_all = skills.copy()
            else:
                shared_all = shared_all.intersection(skills)

        return shared_all


team = TeamSkills()

team.add_member('Anna', ['Python', 'SQL'])
team.add_member('John', ['Python', 'Git'])

print(team.common_skills())

# Task 36: Cinema Seats
#
# Description:
# Create a CinemaHall class.
#
# Constructor arguments:
# rows, seats_per_row
#
# Create seats as a two-dimensional list.
# False means available and True means booked.
#
# Methods:
# book(row, seat) — book a specific seat.
# Return False if already booked, otherwise True.
#
# cancel(row, seat) — cancel a booking.
# Return False if already available, otherwise True.
#
# get_free_count() — return the total number of available seats.
#
# Row and seat numbering starts from 1.
# Assume row and seat are always inside the valid hall range.
#
# Example:
# hall = CinemaHall(3, 4)
# hall.book(2, 3) -> True
# hall.book(2, 3) -> False
# hall.cancel(2, 3) -> True
#
# Bonus:
# get_free_in_row(row) returns a list containing the numbers
# of all available seats in the specified row.

print('-' * 10, 'Task 36: Cinema Seats', sep='\n')


class CinemaHall:
    def __init__(self, rows, seats_per_row):
        self.rows = rows
        self.seats_per_row = seats_per_row
        self.seats = []

        for _ in range(rows):
            self.seats.append([False] * seats_per_row)

    def book(self, row, seat):
        if self.seats[row - 1][seat - 1]:
            return False

        self.seats[row - 1][seat - 1] = True
        return True

    def cancel(self, row, seat):
        if not self.seats[row - 1][seat - 1]:
            return False

        self.seats[row - 1][seat - 1] = False
        return True

    def get_free_count(self):
        free_count = 0

        for row in self.seats:
            for seat in row:
                if not seat:
                    free_count += 1

        return free_count

    def get_free_in_row(self, row):
        free_in_row = []

        for index, seat in enumerate(self.seats[row - 1]):
            if not seat:
                free_in_row.append(index + 1)

        return free_in_row


hall = CinemaHall(3, 4)

hall.book(2, 3)

print('Available seats in the hall:', hall.get_free_count())
print('Available seats in the row:', hall.get_free_in_row(2))

# Task 37: Smart Lock
#
# Description:
# Create a SmartLock class.
#
# The constructor receives the correct PIN:
# lock = SmartLock('2580')
#
# Attributes:
# pin
# is_open = False
# failed_attempts = 0
# blocked = False
#
# enter_pin(pin):
# - return False if the lock is blocked;
# - a correct PIN opens the lock and returns True;
# - a wrong PIN increases failed_attempts and returns False;
# - after 3 wrong attempts, blocked becomes True.
#
# close() closes the lock if it is open.
#
# change_pin(old_pin, new_pin):
# - works only when the lock is not blocked;
# - old_pin must match the current PIN;
# - new_pin must be a string containing exactly 4 digits;
# - return True after a successful change;
# - otherwise return False.
#
# Bonus:
# reset_block(pin) unlocks the lock only with the correct PIN
# and resets failed_attempts to 0.

print('-' * 10, 'Task 37: Smart Lock', sep='\n')


class SmartLock:
    def __init__(self, pin):
        self.pin = pin
        self.is_open = False
        self.blocked = False
        self.failed_attempts = 0

    def enter_pin(self, pin):
        if self.blocked:
            return False

        if pin != self.pin:
            self.failed_attempts += 1

            if self.failed_attempts == 3:
                self.blocked = True

            return False

        self.is_open = True
        return True

    def close(self):
        if self.is_open:
            self.is_open = False

    def change_pin(self, old_pin, new_pin):
        if not self.blocked:
            if old_pin == self.pin:
                if isinstance(new_pin, str) and len(new_pin) == 4 and new_pin.isdigit():
                    self.pin = new_pin

                    return True

        return False

    def reset_block(self, pin):
        if pin == self.pin and self.blocked:
            self.blocked = False
            self.failed_attempts = 0


lock = SmartLock('2580')

print('Status:', lock.enter_pin('2580'))

# Task 38: Movie Watchlist
#
# Description:
# Create a MovieWatchlist class.
#
# Attributes:
# - movies — a list of movie titles;
# - watched — a set of watched movies;
# - ratings — a dictionary of ratings.
#
# add_movie(title):
# - add the movie only if it is not already present;
# - return True if added, otherwise False.
#
# mark_watched(title):
# - only a movie from movies can be marked as watched;
# - add it to watched;
# - return True or False.
#
# rate_movie(title, rating):
# - only watched movies can be rated;
# - rating must be an integer from 1 to 10;
# - a new rating replaces the previous rating;
# - return True or False.
#
# get_unwatched():
# - return unwatched movies
#   in their original insertion order.
#
# Bonus:
# get_favorite() returns the highest-rated movie.
# For equal ratings, return the movie added earlier.

print('-' * 10, 'Task 38: Movie Watchlist', sep='\n')


class MovieWatchlist:
    def __init__(self):
        self.movies = []
        self.watched = set()
        self.ratings = {}

    def add_movie(self, title):
        if title not in self.movies:
            self.movies.append(title)
            return True

        return False

    def mark_watched(self, title):
        if title in self.movies:
            self.watched.add(title)
            return True

        return False

    def rate_movie(self, title, rating):
        if title in self.watched and isinstance(rating, int) and rating in range(1, 11):
            self.ratings[title] = rating
            return True

        return False

    def get_unwatched(self):
        unwatched = []

        for movie in self.movies:
            if movie not in self.watched:
                unwatched.append(movie)

        return unwatched

    def get_favorite(self):
        if not self.ratings:
            return None

        best_movie = None
        best_rating = 0

        for movie in self.movies:
            if movie in self.ratings and self.ratings[movie] > best_rating:
                best_movie = movie
                best_rating = self.ratings[movie]

        return best_movie


watchlist = MovieWatchlist()

watchlist.add_movie('Matrix')
watchlist.add_movie('Alien')

watchlist.mark_watched('Matrix')
watchlist.mark_watched('Alien')

watchlist.rate_movie('Alien', 10)
watchlist.rate_movie('Matrix', 10)

print('Best movie:', watchlist.get_favorite())
