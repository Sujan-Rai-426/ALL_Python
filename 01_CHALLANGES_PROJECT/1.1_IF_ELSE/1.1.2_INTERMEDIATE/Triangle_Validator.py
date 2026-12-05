

# Triangle Validator – Take 3 sides, check if they form a triangle (sum of any two > third).
a = int(input("Side 1: "))
b = int(input("Side 2: "))
c = int(input("Side 3: "))
if a + b > c and b + c > a and a + c > b:
    print("Valid triangle")
else:
    print("Not a valid triangle")
