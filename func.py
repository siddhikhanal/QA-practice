#python function

'''
1. built-in functions
2. user-defined functions
'''
# print("Hello World") 
# name=input("Enter your name: ")
# numbers=[1,2,3,4,5]

# print(len(numbers)) # built-in function
# print(max(numbers)) # built-in function
# print(min(numbers)) # built-in function
# print(sum(numbers)) # built-in function
# print(type(name)) # built-in function

# call the function
# function_name(arguments)

# def greet():
#     print("Hello", "Alice")
#     print("Hello", "Good afternoon")
#     print("Welcome to Python programming")
#     print("Have a great day!")
    
# greet()
# greet()
# greet()
# greet()

'''
def greet(name):
    print("Hello, Good afternoon", name)
    print("Hello, Good evening", name)
    print("Hello, Have a great day!", name)
    print("Hello, Welcome to Python programming", name)
    
greet("Alice")
greet("Bob")
greet("Charlie")
greet("David")
'''

def add(num1, num2):
    result=num1 + num2
    print("The sum of", num1, "and", num2, "is:", result)
    
add(10, 20)

def subtract(num1, num2):
    result=num1 - num2
    print("The difference of", num1, "and", num2, "is:", result)
subtract(40, 15)

def multiply(num1, num2):
    result=num1 * num2
    print("The product of", num1, "and", num2, "is:", result)
multiply(5, 6)

def divide(num1, num2):
    result=num1 / num2
    print("The quotient of", num1, "and", num2, "is:", result)
divide(20, 4)

multiplication=multiply(7, 8)
# print("The multiplication is:", multiplication) 

division=divide(40, 4)
# print("The division is:", division) 