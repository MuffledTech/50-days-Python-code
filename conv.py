def main():
    while True:
        print("\nUnit Converter:")
        print("1. Km to Miles")
        print("2. °C to °F")
        print("3. Exit")

        choice = input("Choose an option (1, 2, or 3): ")

        if choice == '1':
            km = float(input("Enter km: "))
            print(f"{km} km = {km * 0.621371:.2f} miles")
        elif choice == '2':
            c = float(input("Enter °C: "))
            print(f"{c}°C = {(c * 9/5) + 32:.2f}°F")
        elif choice == '3':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please choose 1, 2, or 3.")

if __name__ == "__main__":
    main()
