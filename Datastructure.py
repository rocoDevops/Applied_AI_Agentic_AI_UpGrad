#List
shopping_cart = []
print("Total products in a cart : ", len (shopping_cart))
shopping_cart.append('Milk') #Adding Single Element in List String
shopping_cart.append('Camera')
shopping_cart.append('Lamp')
shopping_cart.append('Redbull')
shopping_cart.append('Beer')
shopping_cart.append('Fruits')
print(shopping_cart)
print(len (shopping_cart))
combo_offer=["backpack", "charger", "datacable", 100] #Extend to add multiple value at the end
shopping_cart.extend(combo_offer)
print(shopping_cart)
print(len (shopping_cart))
print(shopping_cart[-1])
shopping_cart.remove(100) #Removing elements from List
print(shopping_cart)
del shopping_cart[2] #Can delete mutiple element using sliciing 
print(shopping_cart)
delete = shopping_cart.pop() #delete the last element of the lIst. This method works with index also. Does not support slicing. This method return the deleted element
print(delete)
#Simulating mobile gallery delete operation
gallery = ['mountain', 'dog', 'cat', 'tiger']
recycle_bin = gallery.pop(2)
print(recycle_bin)
print(gallery)
gallery.insert(2, recycle_bin)
print(gallery)
#Sort
print(shopping_cart) # Alphabatically Sorted
shopping_cart.sort()
print(shopping_cart)
#Update
print(shopping_cart)
shopping_cart[2] = 'FRUITS'
print(shopping_cart)
#Replace Value
shopping_cart[1] = 'GoPro'
print(shopping_cart)




# objective: to extract Numbers only.

# Approach
# 1. split the string into a list
# 2. traverse through list
# 3. use .isdigit() to filter out numbers
# 4. print numbers
surveyData= "engineer,2040,jeep,vitals,5699,2488,chillhop"
surveyList = surveyData.split(',')
numbers = ''
for item in surveyList:
    if item.isdigit():
        numbers += item + ' '
print(numbers.strip())

'''
You have Recieved this username :

username='captAmerica'

Print :

The First Character
The Last Character
THe 5th Character
The Length of Username
'''
username='captAmerica'
print("The First Character: ", username[0])
print("The Last Character: ", username[-1])
print("The 5th Character: ", username[4])
print("The Length of Username: ", len(username))

'''
A tracking ID is given:

tracking_id = "IND-2026-DEL-7845"

Extract and print:
IND
2026
DEL
7845
'''
tracking_id = "IND-2026-DEL-7845"
parts = tracking_id.split('-')
print(parts[0])
print(parts[1])
print(parts[2])
print(parts[3])
'''
Q3. Can you decode this? A system accidentally stores a message backwards:


message = "noitacilppa"

Print the original message.

'''
message = "noitacilppa"
print(message[::-1])

'''
Q4. Extract the OTP

A notification contains:

notification = "Your OTP is 582941. Do not share it."
Extract only the OTP using slicing.

Expected output:

582941
'''
notification = "Your OTP is 582941. Do not share it."
otp = notification[12:18]
print(otp)

'''
Q5. Build a shopping cart

Create a list containing:

Milk Bread Eggs Apples

Then:

Print the entire list
Print the first item
Print the last item
Print how many items are in the cart
'''
shopping_cart = ['Milk', 'Bread', 'Eggs', 'Apples']
print(shopping_cart)
print(shopping_cart[0])
print(shopping_cart[-1])
print(len(shopping_cart))

'''
Problem Statement

You are building a Password Security Scanner. Given:

password = "Python@123"

Your program should investigate the password and perform these 3 tasks:

Task 1: Check whether the password has at least 8 characters.

Task 2: Check whether it contains:

An uppercase letter
A lowercase letter
A number
A special character

Task 3: Count the number of digits and display all special characters.

Expected Output
Password length is acceptable
Uppercase: Found
Lowercase: Found
Number: Found
Special character: Found

Number of digits: 3
Special characters: @

[ ]

'''
password = "Python@123"
if len(password) >= 8:
    print("Password length is acceptable")
else:
    print("Password length is not acceptable")

# Task 2: Check for character types
import string

uppercase_found = False
lowercase_found = False
number_found = False
special_char_found = False

for char in password:
    if char.isupper():
        uppercase_found = True
    elif char.islower():
        lowercase_found = True
    elif char.isdigit():
        number_found = True
    elif char in string.punctuation:
        special_char_found = True

print("Uppercase: ", "Found" if uppercase_found else "Not Found")
print("Lowercase: ", "Found" if lowercase_found else "Not Found")
print("Number: ", "Found" if number_found else "Not Found")
print("Special character: ", "Found" if special_char_found else "Not Found")

# Task 3: Count digits and display special characters
digit_count = sum(char.isdigit() for char in password)
special_chars = ''.join(char for char in password if char in string.punctuation)

print("Number of digits: ", digit_count)
print("Special characters: ", special_chars)

#Tuple, Set & Dictionary Examples
#Tuple knows for it's read only nature. 
#It simply mean once a tuple is created, elements in tuple can not be changed.
# 1 - A Tuple is created / represented using  ( ) .
# 2 - A Tuple Allows Mixed DataType Elements & Duplicates too.
# 3 - A Tuple is Immutable Data Structure , it simply means once a tuple is created you cannot :
#❌ Add Element
#❌ Delete Element
#❌ Update Element
#❌ Sort Elements.
#Can a list inside Tuple be modified?
# Yes, the list inside a tuple can be modified because the list itself is mutable, even though the tuple is immutable.
# Example:
my_tuple = (1, 2, [3, 4])
my_tuple[2].append(5)
print(my_tuple)  # Output: (1, 2, [3, 4, 5])

movies = ('avenger' ,'thor' , ['busanTrain','dhamaal' , 'monkeyKing'] , 'Adam')
del movies[2][1]
print (movies)

'''
You are Provided with Netflix 🎥 Movies Data

netflix_movies = (
    ("Extraction", 2020, "Action", "R"),
    ("The Irishman", 2019, "Crime", "R"),
    ("Bird Box", 2018, "Thriller", "R"),
    ("Enola Holmes", 2020, "Mystery", "PG-13"),
    ("Red Notice", 2021, "Comedy", "PG-13"),
)
Task -

1 Print Only Movie Names
2 Print Only 'PG-13' Rated Movies
3 Print Each movie Detail in the Below Format : 'Extraction(2020) - Genre: Action - Rated-R'
'''
netflix_movies = (
    ("Extraction", 2020, "Action", "R"),
    ("The Irishman", 2019, "Crime", "R"),
    ("Bird Box", 2018, "Thriller", "R"),
    ("Enola Holmes", 2020, "Mystery", "PG-13"),
    ("Red Notice", 2021, "Comedy", "PG-13"),
)

# 1 Print Only Movie Names
for movie in netflix_movies:
    print(movie[0])

# 2 Print Only 'PG-13' Rated Movies
for movie in netflix_movies:
    if movie[3] == "PG-13":
        print(movie[0])

# 3 Print Each movie Detail in the Below Format : 'Extraction(2020) - Genre: Action - Rated-R'
for movie in netflix_movies:
    print(f"{movie[0]}({movie[1]}) - Genre: {movie[2]} - Rated-{movie[3]}")

#Set
#It removes duplicates and stores only unique elements.
my_set = {1, 2, 2, 3, 4, 4, 5}
print(my_set)  # Output: {1, 2, 3, 4, 5}
# Adding an element to the set
my_set.add(6)
print(my_set)  # Output: {1, 2, 3, 4, 5, 6}

# Removing an element from the set
my_set.remove(3)
print(my_set)  # Output: {1, 2, 4, 5, 6}

# Checking if an element exists in the set
print(4 in my_set)  # Output: True
print(3 in my_set)  # Output: False

# Iterating over the set
for element in my_set:
    print(element)

alesTeam = {'andika','peter','casslyn','samantha','harbor'}

marketingTeam = {'zhining','andika','mikitong','casslyn' ,'manoj'}

'''
Task 1- You are Asked to Find Employees working for Multiple Teams.
Answer: Intersection - this helps us find common Elements.
'''
common_employees = alesTeam.intersection(marketingTeam)
print(common_employees)  # Output: {'andika', 'casslyn'}

'''
You are in charge of the cake for a child's birthday. You have decided the cake will have one candle for each year of their total age. They will only be able to blow out the tallest of the candles. Count how many candles are tallest.

Here are some example intros:

candles= [4,4,1,3] The maximum height candles are 4 units high. There are 2 of them, so return 2.

Examples birthdayCakeCandles([4,4,1,3]) ➞ 2

birthdayCakeCandles([3,2,1,3])➞ 2

birthdayCakeCandles([82, 49, 82, 82, 41, 82, 15, 63, 38, 25]) ➞ 4
Do not use Max function. Use reduce function from functools module.
'''
from functools import reduce

def birthdayCakeCandles(candles):
    tallest = reduce(lambda a, b: a if a > b else b, candles)
    return candles.count(tallest)
# Test cases
print(birthdayCakeCandles([4,4,1,3]))  # Output: 2
print(birthdayCakeCandles([3,2,1,3]))  # Output: 2
print(birthdayCakeCandles([82, 49, 82, 82, 41, 82, 15, 63, 38, 25]))  # Output: 4

'''
** Given this nested dictionary grab the word "hello". Be prepared, this will be annoying/tricky **

d = {'k1':[1,2,3,{'tricky':['oh','man','inception',{'target':[1,2,3,'hello']}]}]}
'''
d = {'k1':[1,2,3,{'tricky':['oh','man','inception',{'target':[1,2,3,'hello']}]}]}
print(d['k1'][3]['tricky'][3]['target'][3])

'''
🏦 Bank Transactions Analyzer
Concept : Tuple + Loops + Conditions + Calculations + Problem Solving.

USE CASE : A Bank S tores a Customer's Transactions.

Positive Values : Money Deposited Negative Values : Money Withdrawn

transactions = ( 5000 , -1200 , -500 , 3000 , -800 , 2000 , -1500) Your TASK :

1  - Calculate the Total Money Deposited.
2  - Calculate the Total Money Withdrawn.
3  - Calculate the final Balance.
4  - Count the Number of Withdrawls.
5  - Find the Largest Withdrawl.
'''
transactions = (5000, -1200, -500, 3000, -800, 2000, -1500)
# Calculate the Total Money Deposited
total_deposited = sum(amount for amount in transactions if amount > 0)
print(total_deposited)
# Calculate the Total Money Withdrawn
total_withdrawn = sum(amount for amount in transactions if amount < 0)
print(total_withdrawn)

# Calculate the Final Balance
final_balance = total_deposited + total_withdrawn
print(final_balance)

# Count the Number of Withdrawals
num_withdrawals = sum(1 for amount in transactions if amount < 0)
print(num_withdrawals)

# Find the Largest Withdrawal
largest_withdrawal = min(amount for amount in transactions if amount < 0)
print(largest_withdrawal)

