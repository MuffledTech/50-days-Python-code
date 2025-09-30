# Install this once in your environment if needed:
# pip install word2number

from word2number import w2n

def words_to_number(text):
    try:
        # try to convert
        num = w2n.word_to_num(text.lower())
        return num
    except:
        # if conversion fails, return None
        return None

# Example usage:
while True:
    user_input = input("Enter number in words (or 'exit'): ")
    if user_input.lower() == 'exit':
        break
    result = words_to_number(user_input)
    if result is not None:
        print("Output:", result)
    else:
        print("❌ Invalid number words! Please try again.")
