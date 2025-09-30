from word2number import w2n

# extra scale words we want to support
SCALE_WORDS = {
    "thousand": 1_000,
    "million": 1_000_000,
    "billion": 1_000_000_000,
    "trillion": 1_000_000_000_000  # you can add more if you want
}

def words_to_number(text):
    text = text.lower().strip()
    words = text.split()

    # check if any known scale word is in the input
    for scale, value in SCALE_WORDS.items():
        if scale in words:
            # remove the scale word from the text
            main_part = text.replace(scale, "").strip()
            if main_part == "":  # if nothing left, assume "one"
                main_part = "one"
            try:
                base = w2n.word_to_num(main_part)
                return base * value
            except:
                return None

    # if no scale word, just try directly
    try:
        return w2n.word_to_num(text)
    except:
        return None

# main program loop
while True:
    user_input = input("Enter number in words (or 'exit'): ")
    if user_input.lower() == "exit":
        break
    result = words_to_number(user_input)
    if result is None:
        print("❌ Sorry, I didn't understand that. Try again!")
    else:
        print("Output:", result)
