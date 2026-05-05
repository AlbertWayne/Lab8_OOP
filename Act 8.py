# Part 1
class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year
    
    def display_info(self):
        return f"{self.year} {self.brand} {self.model}"
    
# Try it 
class Laptop:
    def __init__(self, brand, processor, ram):
        self.brand = brand
        self.processor = processor
        self.ram = ram

    def get_specs(self):
        return f"Laptop Specs: {self.brand} | {self.processor} | {self.ram}GB RAM"

my_laptop = Laptop("Apple", "M2", 16)

print(my_laptop.get_specs())

my_car = Car("Toyota", "Corolla", 2022)

print(my_car.display_info())

# Part 2
class BankAccount:
    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.__balance = balance # Private attribute
    def deposit(self, amount):
        self.__balance += amount
        return f"New balance: ${self.__balance}"
    def get_balance(self):
        return f"Balance: ${self.__balance}"
account = BankAccount("Alice", 5000)
print(account.deposit(1500))
print(account.get_balance())

#Try it
class StudentRecord:
    def __init__(self):
        self.__grades = []
    def add_grade(self, grade):
        self.__grades.append(grade)
        print(f"Added grade: {grade}")
    def get_all_grades(self):
        return self.__grades
student = StudentRecord()
student.add_grade(85)
student.add_grade(92)
student.add_grade(88)
print(f"Final Grade List: {student.get_all_grades()}")

# Part 3
class Person:
    def __init__(self, name):
        self.name = name
    def introduce(self):
        return f"Hi, I'm {self.name}."
class Student(Person):
    def introduce(self):
        return f"Hi, I'm {self.name}, and I'm a student."
person = Person("Allen")
student = Student("Mark")
print(person.introduce())
print(student.introduce()) 

#Try it
class Device:
    def __init__(self, device_name):
        self.device_name = device_name
    def power_on(self):
        print(f"The {self.device_name} is now powered on.")
class Smartphone(Device):
    def power_on(self):
        print(f"The {self.device_name} is booting up... Welcome!")
generic_device = Device("Generic Tablet")
generic_device.power_on()
my_phone = Smartphone("iPhone 15")
my_phone.power_on()

# Part 4
class Shape:
    def area(self):
        return "Calculating area..."
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
def area(self):
        return 3.14 * self.radius * self.radius
class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width
def area(self):
        return self.length * self.width
circle = Circle(5)
rectangle = Rectangle(4, 6)
print(f"Circle area: {circle.area()}")
print(f"Rectangle area: {rectangle.area()}")

#Try it
class Device:
    def power_on(self):
        print("Device is powering on...")
class Smartphone(Device):
    def power_on(self):
        print("Smartphone booting... Welcome to your mobile OS.")
class Laptop(Device):
    def power_on(self):
        print("Laptop starting... Loading desktop environment.")
def start_device(device):
    device.power_on()
my_phone = Smartphone()
my_laptop = Laptop()
start_device(my_phone)
start_device(my_laptop)

#Part 5
import datetime
current_time = datetime.datetime.now()
print("Current Date and Time:", current_time.strftime("%Y-%m-%d %H:%M:%S"))

#Try it
import random
import os
print(random.random())
print(os.name)

#Part 6
class MathOperations:
    @staticmethod
    def square(num):
        return num * num
user_input = int(input("Enter a number to square: "))
result = MathOperations.square(user_input)
print("Square of", user_input, ":", result)

#Try it
class TemperatureConverter:
    @staticmethod
    def celsius_to_fahrenheit(celsius):
        return (celsius * 9/5) + 32
c_val = float(input("Enter temperature in Celsius: "))
f_val = TemperatureConverter.celsius_to_fahrenheit(c_val)
print(f"{c_val} Celsius is {f_val} Fahrenheit")

#Part 7
class BankAccount:
    def __init__(self, balance):
        self.balance = balance
    def __add__(self, other):
        return BankAccount(self.balance + other.balance)
account1 = BankAccount(5000)
account2 = BankAccount(3000)
total_balance = account1 + account2 
print(f"Total Balance: P{total_balance.balance}")

#Try it
class TemperatureConverter:
    @staticmethod
    def celsius_to_fahrenheit(celsius):
        return (celsius * 9/5) + 32
c_val = float(input("Enter temperature in Celsius: "))
f_val = TemperatureConverter.celsius_to_fahrenheit(c_val)
print(f"{c_val} Celsius is {f_val} Fahrenheit")
class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)
    def __sub__(self, other):
        return Vector(self.x - other.x, self.y - other.y)
    def __repr__(self):
        return f"Vector({self.x}, {self.y})"
v1 = Vector(5, 10)
v2 = Vector(2, 4)
print(v1 + v2)
print(v1 - v2)

#Part 8
from abc import ABC, abstractmethod
class Appliance(ABC):
    @abstractmethod
    def turn_on(self):
        pass
class WashingMachine(Appliance):
    def turn_on(self):
        return "Washing machine is now running."
wm = WashingMachine()
print(wm.turn_on())

#Try it
class TemperatureConverter:
    @staticmethod
    def celsius_to_fahrenheit(celsius):
        return (celsius * 9/5) + 32
c_val = float(input("Enter temperature in Celsius: "))
f_val = TemperatureConverter.celsius_to_fahrenheit(c_val)
print(f"{c_val} Celsius is {f_val} Fahrenheit")
class Appliance:
    def turn_on(self):
        return "Appliance is on."
class Refrigerator(Appliance):
    def turn_on(self):
        return "Refrigerator is now cooling."
my_fridge = Refrigerator()
print(my_fridge.turn_on())

#Part 9
class A:
    def show(self):
        return "Class A"
class B(A):
    def show(self):
        return "Class B"
class C(A):
    def show(self):
        return "Class C"
class D(B, C):
    pass # Inherits show() based on MRO
obj = D()
print(obj.show()) # Output depends on MRO