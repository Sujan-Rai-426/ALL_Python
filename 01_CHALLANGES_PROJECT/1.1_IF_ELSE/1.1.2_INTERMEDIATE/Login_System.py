
# Login System – Ask username & password. Correct both → "Welcome", wrong username → "User not found", wrong password → "Wrong password".

username = input("Enter your username: ")
password = input("Enter your password: ")

if username == "admin" and password == "admin123":
    print("Welcome")
elif username != "admin":
    print("User not found")
else:
    print("Wrong password")
