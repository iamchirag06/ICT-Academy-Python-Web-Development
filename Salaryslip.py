#Salary Slip

while True:
    empname = input("Enter the Employee Name :").upper().strip()
    if(len(empname)==0):
        print("Sorry! Name is Blank...")
        continue
    else:
        break
while True:   
    salary = int(input("Enter Salary:"))
    if (salary < 25000):
        print("Sorry! Salary can not be Less than 25K")
        continue
    else:
        bonus = salary*.3
        break


print("NAME\t\t\tSALARY\t\tBONUS")
print("****\t\t\t******\t\t*****")
print("%s\t\t%.2f\t\t%.2f" %(empname,salary,bonus))        