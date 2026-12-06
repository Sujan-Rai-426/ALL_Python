
# COUNT THE NUMBER OF VOWEL IN A STRING:

def vowel_counter(string):
    count = 0
    for char in string.lower():
        if char in "aeiou":
            count += 1
    return count

name=input("Enter your name: ")
print(f"Number of vowels in {name}: {vowel_counter(name)}") 