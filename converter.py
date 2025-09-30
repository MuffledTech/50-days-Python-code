def main():
    print("Unit Converter:\n1. Km to Miles\n2. °C to °F")
    choice = input("Choose 1 or 2: ")

    if choice == '1':
        km = float(input("Enter km: "))
        print(f"{km} km = {km * 0.621371:.2f} miles")
    elif choice == '2':
        c = float(input("Enter °C: "))
        print(f"{c}°C = {(c * 9/5) + 32:.2f}°F")
    else:
        print("Invalid choice.")

if __name__ == "__main__":
    main()
