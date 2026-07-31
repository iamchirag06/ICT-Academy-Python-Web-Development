# Finding the factors of a number

num = int(input("Enter Your Number: "))
print("List of factors are:")
for x in range(1,num+1):
    result = num % x
    if (result == 0):
        print(x)

print("END OF PROGRAM")