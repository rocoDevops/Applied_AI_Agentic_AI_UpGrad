#Varibale and Datatypes (17/10/2026 - Live Session)
#Varibale is the name to palceholder in RAM
#Computing Resources - > CPU, RAM, DISK
student_name = "John Doe"  # String
age = 22
marks = 85.4
is_present = True
feedback = None  # NoneType

print("Student Name:", student_name)
print("Age:", age)
print("Marks:", marks)
print("Is Present:", is_present)
print("Feedback:", feedback)

print(type(student_name))  # <class 'str'>
print(type(age))           # <class 'int'>
print(type(marks))         # <class 'float'>
print(type(is_present))    # <class 'bool'>
print(type(feedback))      # <class 'NoneType'>

a =17
b = 5
print("Addition:", a + b)        # 22
print("Subtraction:", a - b)     # 12
print("Multiplication:", a * b)  # 85
print("Division:", a / b)        # 3.4
print("Floor Division:", a // b)  # 3
print("Modulus:", a % b)         # 2
print("Exponentiation:", a ** b)  # 1419857

#Conversion between data types
num_str = "123"
num_int = int(num_str)  # Convert string to integer
print("Converted Integer:", num_int)  # 123
print(type(num_int))  # <class 'int'>

age_A = input("Enter your age: ")
age_B = int(age_A)  # Convert string input to integer
print("Your age is:", age_B)
print("Your age in 5 years will be:", age_B + 5)  # Example of using the converted integer

#String 
raw_name = "  Alice Smith  "
print(raw_name)  # "  Alice Smith  "
print(raw_name.strip())  # "Alice Smith" #Strip will remove the spaces from the start 
#and end of the string
print(raw_name.upper().strip())  # "  ALICE SMITH  " #upper() will convert the string to uppercase
print(raw_name.lower().strip())  # "  alice smith  " #lower() will convert the string to lowercase  
#Indexing and Slicing
name = raw_name.strip()  # "Alice Smith"
print(name[0])  # 'A' - First character
print(name[-1])  # 'h' - Last character
print(name[:5])  # 'Alice' - First 5 characters
print(name[6:])  # 'Smith' - From index 6 to the end

#CPU is computing resources and how to use it -> Process Instruction
#Speed - Ghz, 1 Ghz = 10^9 instructions per second

#List
scores = [85, 90, 78, 92, 88]
scores.append(95)  # Add a new score
print("Scores:", scores)  # [85, 90, 78, 92, 88, 95]
print(len(scores))  # 6
print(sum(scores))  # 528
print(min(scores))  # 78
print(max(scores))  # 95
#help us to store the data in sequential manner and we can access the data using index
sorted_scores = sorted(scores)  # Sort the scores
print("Sorted Scores:", sorted_scores) 

#tuple can not change the values once it is created. It is immutable.
student_info = ("Alice", 22, 85.4)  # Tuple
student_name, student_age, student_marks = student_info  # Unpacking
print("Student Name:", student_name)  # Alice
print("Student Age:", student_age)    # 22
print("Student Marks:", student_marks)  # 85.4

#Set stores distinct values and it is unordered collection of data. It does not allow duplicates.
cities = ["Banaglore", "Mumbai", "Delhi", "Mumbai"]
print("Cities List:", cities)  # ['Banaglore', 'Mumbai', 'Delhi']
unique_cities = set(cities)  # Create a set from the list of cities
print("Unique Cities:", unique_cities)  # {'Los Angeles', 'Chicago', 'New York', 'Phoenix', 'Houston'}

python_students ={"Bob", "Rahul", "Meera"}  # Set
ds_students = {"David", "Meera"}
print(python_students.union(ds_students))  # Union of two sets
print(python_students.intersection(ds_students))  # Intersection of two sets. Present in both sets
print(python_students.difference(ds_students))  # Difference of two sets

#Dictionary is a collection of key-value pairs. It is unordered and mutable.
student ={
    "id": "S101",
    "name": "Alice",
    "score": 85.4,
    "city": "Kolkata"
}
print(student["name"])  # Accessing value by key
student["score"] = 90.0  # Updating value
print(student)  # {'id': 'S101', 'name': 'Alice', 'score': 90.0, 'city': 'Kolkata'}
student[is_present] = True  # Adding a new key-value pair
for key, value in student.items():  # Iterating through dictionary
    print(f"{key}: {value}")
#Faster searching and retrieval of data using key-value pairs using dictionary. 
#It is unordered collection of data. It does not allow duplicates.
#hashing example
scores = {"Alice": 85, "Bob": 90, "Charlie": 78}

#numpy
#pyhton list is not good for the large data and it is slow for the large data. 
#It is not good for the mathematical operations for the large dataset
#python lists are general purpose and it is slow
#numpy is used to store data directly and is faster for numerical calculation. 
import numpy as np
numpy_array = np.array([1, 2, 3, 4, 5])  # Creating a numpy array
#x6000 -> 1
#x6008 -> 2
#x6016 -> 3
#x6024 -> 4
#x6032 -> 5
#For list actual value is stored in somewhere in the memory and list will 
#store the address of the value.
#For numpy array actual value is stored in the memory and 
#numpy array will store the value directly.

