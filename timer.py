import time

def countdown_timer(seconds):
    while seconds:
        mins, secs = divmod(seconds, 60)
        timer = '{:02d}:{:02d}'.format(mins, secs)
        print(timer, end="\r")  # Overwrite the timer in the console
        time.sleep(1)
        seconds -= 1

    print("Time's up!")

if __name__ == "__main__":
    # Set the timer duration in seconds
    try:
        seconds = int(input("Enter the timer duration in seconds: "))
        countdown_timer(seconds)
    except ValueError:
        print("Please enter a valid integer for seconds.")
