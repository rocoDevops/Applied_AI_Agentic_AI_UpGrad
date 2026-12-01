#Pandas is a programming based approach towards
# Data Pre Processing / Cleaning
# Data Analysis
# Data Manipulation
#Pandas is Built on Top of Numpy- it simpy means it uses ND Array internally to Store Data.
# Advantages that ND Array Brings in pandas
    # Basic Maths / Stats
    # Memory Optimization
    # Fast Performance
import pandas as pd
#Fact: Similar to Numpy , Pandas provides its own data structures for storing & Processing Data.
# it is
# Series
# DataFrame
#When to use Series & DataFrame ?
# Series - it is used to store, process and analyse 1D or Linear Data. eg. Like List in Python.
# DataFrame - it is used to store , process and analyse 2D or Tabular Data eg. Like Sheet in Excel.

#creating a Series in Pandas
#Series is a 1D data structure in Pandas that can hold any data type (integer, float, string, etc.) 
#and is similar to a column in a spreadsheet or a database
distance_travled = [ 91, 150, 220, 140, 160]
# Please Observe: above is a python list , in order to leverage pandas built in fuctions
# i must convert List -> Series
# pd.Series() - used to  convert List-> Series
mySeries = pd.Series(distance_travled)
print(type(mySeries)) #<class 'pandas.core.series.Series'>
print(mySeries) # it will print the series with index and values
print('Data ', mySeries)
print( 'Longest Distance Traveled ', mySeries.max())
print('Shortest Distance Traveled ', mySeries.min())
print('Total Distance Traveled ',mySeries.sum())
print('Median Distance  ', mySeries.median())
print('Mean Distance ', mySeries.mean())
print('Standard Deviation',mySeries.std())

#DataFrame is a 2D data structure in Pandas that can hold multiple data types (integer, float, string, etc.)
# and is similar to a table in a relational database or a spreadsheet.
#creating a DataFrame in Pandas
#DataFrame is a 2D data structure in Pandas that can hold multiple data types
# (integer, float, string, etc.) and is similar to a table in a relational
# database or a spreadsheet.
#creating a DataFrame in Pandas
nba = pd.read_csv('nba.csv')
print(type(nba)) #<class 'pandas.core.frame.DataFrame'>
print(nba)
#NaN represents missing or null values in a DataFrame. 
#It stands for "Not a Number" and is used 
#to indicate that a particular cell in the DataFrame does not contain any valid data. 
#In Pandas, NaN is represented by the numpy.nan object, 
#which is a special floating-point value that is used to represent missing or undefined values in numerical computations.

#DataInspection in Pandas
#Count of Rows and Columns in DataFrame
print(len(nba)) #Count of Rows
print(nba.shape) #Count of Rows and Columns
print(nba.columns) #List of Column Names
print(nba.dtypes) #Data Types of Each Column
print(nba.describe()) #Statistical Summary of Numeric Columns
print(nba.info())#information about the DataFrame, including the number of non-null values in each column and the data types of each column.
print(nba.isna().sum()) #Count of Missing Values in Each Column
print(nba.head()) #First 5 Rows of DataFrame
print(nba.tail()) #Last 5 Rows of DataFrame
print(nba.head(10)) #First 10 Rows of DataFrame
print(nba.index) #Index of DataFrame
print(nba.Name.head(3)) #First 3 Rows of Name Column
print(nba['Name'].head(3)) #First 3 Rows of Name Column
choice = ['Name','Age','Salary']#List of Columns to Select
print(nba[ choice ].head(3))#First 3 Rows of Selected Columns
print(nba[['Name','Age','Salary']].head(3))#First 3 Rows of Selected Columns
#Find Players from Texas college
print(nba[nba.College == 'Texas']) #Players from Texas College 
#Careting a Sub Dataframe is a good practice to avoid modifying the original DataFrame.
texasplayers = nba[nba.College == 'Texas'] #Players from Texas College
print(texasplayers) #Players from Texas College
#Find All Players from 'Toronto Raptors' Team.
torontoplayers = nba[nba.Team == 'Toronto Raptors'] #Players from Toronto Raptors Team
print(torontoplayers) #Players from Toronto Raptors Team
#How many records are there for 'Toronto Raptors' Team ?
print("Total records for Toronto Raptors: ", len(torontoplayers)) #Count of Players from Toronto Raptors Team
#You are Asked to find players from 'Texas' College playing for 'PG' Position. Using logical and
c1 = nba.College == 'Texas' #Condition 1
c2 = nba.Position == 'PG' #Condition 2
texas_pg_players = nba[c1 & c2] #Players from Texas College playing for PG Position
print(texas_pg_players) #Players from Texas College playing for PG Position
print(nba [(nba.College == 'Texas') & (nba.Position == 'PG')]) #Players from Texas College playing for PG Position
#logical OR
print(nba[ (nba.Position == 'PG') |  (nba.Position == 'SF')])