#task1:Login System
correct_username = "admin"
username = input("Enter username: ")
if username == correct_username:
    print("Login Successful")
else:
    print("Invalid Username")
#task2Restaurant Menu Selection

print("Welcome to Our Restaurant!")

print("1. Pizza")
print("2. Burger")
print("3. Biryani")

choice = int(input("Enter your choice: "))

if choice == 1:
    print("You selected Pizza")
elif choice == 2:
    print("You selected Burger")
elif choice == 3:
    print("You selected Biryani")
else:
    print("Invalid Choice")
