#While Loop
#The while loop is a construct associated with a block of code and a condition. 
#So long as that condition is met, the block of code will keep executing.
i = 1
while i <=10:
    print(i)
    i += 1
i = 1
while i <= 10:
    print('*' * i)
    i += 1
print('Value of i:', i)
while i > 0:
    print('*' * i)
    i -= 1
print('Value of i after decrementing:', i)
#Jump statements in Python include 'break', 'continue', and 'pass'.
#Continue statement is used to skip the current iteration and move to the next iteration of the loop.
#Break statement is used to exit the loop prematurely when a certain condition is met.
#Pass statement is used as a placeholder and does nothing when executed.
#Continue statement example:
i = 0
while i < 10:
    i += 1
    if i % 2 == 0:
        continue
    print(i)
print('Loop ended, value of i:', i)
#Break statement example:
i = 0
while i < 10:
    i += 1
    if i == 7:
        break
    print(i)
print('Loop ended, value of i:', i)

#Pass statement example:
i = 0
while i < 10:
    i += 1
    if i % 2 == 0:
        pass
    print(i)
print('Loop ended, value of i:', i)
