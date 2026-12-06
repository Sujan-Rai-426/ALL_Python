def valid_palindrome(string):
    l=0
    r=len(string)-1
    while l<r:
        while l<r and not string[l].isalnum():
            l+=1
        while l<r and not string[r].isalnum():
            r-=1
        if string[l].lower()!=string[r].lower():
            return False
        l+=1
        r-=1
    return True


input_string=input("Enter a string: ")
print(f"Is the string '{input_string}' a valid palindrome? {valid_palindrome(input_string)}")