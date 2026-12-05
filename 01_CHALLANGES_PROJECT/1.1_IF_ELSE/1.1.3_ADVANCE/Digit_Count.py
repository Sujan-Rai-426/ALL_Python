
#  Number Range Classifier – Classify a number into ranges but only using if-else (no loops) for e.g. tell how many digits it has.

num = int(input("Enter a number: "))
if num < 0:
    num = -num
if num < 10:
    print("1 digit")
elif num < 100:
    print("2 digits")
elif num < 1000:
    print("3 digits")
elif num < 10000:
    print("4 digits")
elif num < 100000:
    print("5 digits")
else:
    print("6 or more digits")
