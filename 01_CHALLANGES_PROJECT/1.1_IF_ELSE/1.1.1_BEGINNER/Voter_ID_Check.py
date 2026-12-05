# Voter ID Check – Ask age. If age ≥ 18 → "Eligible to vote", else → "Not eligible".

age = int(input("Enter your age: "))
citizenship = input("Are you a Nepali? (yes/no): ")
if age>=18 and citizenship.lower() == "yes":
    print("Eligible to vote in Nepal")
else:
    print("Not eligible to vote in Nepal")