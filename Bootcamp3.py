#String & List
# Strings & List

#     Strings Functions / Indexes/Slicing
#     List Operations
#     String Manipulation
msg = "cRocODILE"
print(msg.upper())
print(msg.lower())
print(msg.capitalize())
print(msg.title())
print(msg.swapcase())
price = "512"
print(price.isdigit())#it checks if string can be converted to a digit

OTP="your otp is 5799. Do not  share it"
Start = OTP.index('s')+2
End = Start + 4
print(OTP[Start:End])