#Functions in Python represnts a block of code / split taht is used for solving specific task.
# Syntax:
# def function_name(parameters):
#     # code block
#     return result
def greet():
    print("Hello, welcome!")
#Function needed to called or executed
greet()
#Another advantge of function is code reuseability
greet()  # Reusing the function to demonstrate code reuseability
def wish():
    User = input("Enter Your Name:")
    print(f"Best wishes for your success, {User}!")
wish()

#Varibale Scope in Python 
#A local variable is defined inside a function and can only be accessed within that function.
#A global variable is defined outside any function and can be accessed throughout the program.
#We can use Global Scope variable inside teh function and outside the function as well
animal = "Tiger"

def showAnimal():
    print(f"The animal is: {animal}") #Accessing Global Scope variable inside the function
showAnimal()
print(f"The global animal is: {animal}")#Accessing Global Scope variable outside the function

#Local Scope variable
def flower():
    color = "red"
    print(f"The color of the flower is: {color}") #Accessing Local Scope variable inside the function
flower()
#Trying to access Local Scope variable outside the function will result in an error
# print(f"The color of the flower is: {color}") # Uncommenting this line will raise a NameError because 'color' is not defined in the global scope
#If global and local varibales have the same name, the local variable will take precedence inside the function.

balance = 100  # Global variable

def check_balance():
    print (f'The current balance is: {balance}') #Accessing Global variable inside the function
check_balance()  # Calling the function to demonstrate accessing the global variable inside the function

#If a local variable has the same name as a global variable, the local variable will take precedence inside the function.
balance = 100  # Global variable

def update_balance():
    balance = 50  # Local variable with the same name as the global variable
    print(f"The updated balance inside the function is: {balance}")  # Accessing the local variable

update_balance()
print(f"The global balance outside the function is: {balance}")  # Accessing the global variable

#global is the keyword in python used to declare that a variable inside a function is global, 
#allowing you to modify the global variable from within the function.
counter = 10

def inc_counter():
    global counter 
    counter += 1
    print(f'Incerment Counter Global: {counter}')
inc_counter()

bal = 5000

def fixed_withdrawal():
    global bal
    bal = 3000 # Modifying the global variable inside the function
    print(bal)
fixed_withdrawal()
print(bal)  # Accessing the global variable outside the function to show it remains unchanged

score = 50

def increase_score():
    bonus = 10 # Local variable to store the bonus points
    global score # Declaring that 'score' refers to the global variable
    score += bonus # Modifying the global variable by adding the local bonus points
    print(f'The increased score is: {score}')
increase_score()  # Calling the function to demonstrate modifying the global variable

#Parametarised Function
