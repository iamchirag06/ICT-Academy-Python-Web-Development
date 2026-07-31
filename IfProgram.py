# Input a No and Check if it is divisible by 5 or 8 or by Both

number = int(input("Enter a Number:"))

rem1 = number % 5
rem2 = number % 8

if( rem1 == 0 and rem2 == 0):
    print(f"{number} is Divisible by Both 5 and 8.")
elif (rem1==0 and rem2!=0):
    print(f"{number} is Divisible by 5 but not by 8.")
elif(rem1!=0 and rem2==0):
    print(f"{number} is Divisble by 8 but not by 5.")
elif(rem1!=0 and rem2!=0):
    print(f"{number} is not Divisible by Both 5 and 8.")
print("END OF PROGRAM")