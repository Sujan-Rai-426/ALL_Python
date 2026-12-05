

# Movie Ticket Pricing – Age-based + day-based + student discount logic.

age = int(input("Enter age: "))
day = input("Enter day (weekday/weekend): ").lower()
is_student = input("Are you a student? (yes/no): ").lower()
price = 200
if age < 12:
    price = 100
elif age > 60:
    price = 150
if day == "weekend":
    price += 50
if is_student == "yes":
    price -= 30
print("Ticket price:", price)
