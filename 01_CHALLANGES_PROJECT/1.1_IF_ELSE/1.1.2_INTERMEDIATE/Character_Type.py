

# Character Type – Input a character → vowel / consonant / digit / special symbol.

ch = input("Enter a single character: ")
if len(ch) != 1:
    print("Please enter only one character")
elif ch.lower() in "aeiou":
    print("Vowel")
elif ch.isalpha():
    print("Consonant")
elif ch.isdigit():
    print("Digit")
else:
    print("Special symbol")
