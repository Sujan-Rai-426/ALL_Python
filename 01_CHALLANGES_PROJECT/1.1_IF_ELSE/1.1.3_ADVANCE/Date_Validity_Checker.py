
#  Date Validity Checker – Input day, month, year → check if valid (including leap year logic).

day = int(input("Enter day: "))
month = int(input("Enter month: "))
year = int(input("Enter year: "))
is_leap = (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)
if month < 1 or month > 12:
    print("Invalid month")
elif day < 1:
    print("Invalid day")
elif month in [1, 3, 5, 7, 8, 10, 12]:
    if day <= 31:
        print("Valid date")
    else:
        print("Invalid day")
elif month in [4, 6, 9, 11]:
    if day <= 30:
        print("Valid date")
    else:
        print("Invalid day")
else:  # February
    if is_leap and day <= 29:
        print("Valid date")
    elif not is_leap and day <= 28:
        print("Valid date")
    else:
        print("Invalid day")
