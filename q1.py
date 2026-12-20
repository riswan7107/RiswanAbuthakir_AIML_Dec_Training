username = input("Enter username: ")
if len(username.strip()) < 5:
    print("Invalid: Username must have at least 5 characters")
elif username.strip() == "":
    print("Invalid: Username cannot contain only spaces")
elif username.lower() == "admin":
    print("Invalid: Admin username is not allowed")
else:
    print("Valid Username")
