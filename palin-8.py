text = input("Enter a word to check if it is a palindrome: ")

cleaned_text = text.replace(" ", " ").lower()

if cleaned_text == cleaned_text[::-1]:
    print("yes! It is a palindrome.")
else:
    print("no! It is not a palindrome.")