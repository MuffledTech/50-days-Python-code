import time
from datetime import datetime

def set_alarm(alarm_time):
    print(f"Alarm set for {alarm_time}.")
    while True:
        # Get the current time
        current_time = datetime.now().strftime("%H:%M")
        print(f"Current time: {current_time}", end="\r")  # Overwrite the current time in the console
        
        # Check if the current time matches the alarm time
        if current_time == alarm_time:
            print("\nAlarm ringing! Time to wake up!")
            break
        
        # Sleep for 30 seconds before checking the time again
        time.sleep(30)

if __name__ == "__main__":
    # Set the alarm time in HH:MM format
    alarm_time = input("Enter the alarm time (HH:MM): ")
    set_alarm(alarm_time)
