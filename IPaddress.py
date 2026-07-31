ip = input("Enter the IP Address: ").strip(".")
octats = ip.split(".")

print("List of Octats are:")
for x in octats:
    print(x)