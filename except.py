# Example: Handling errors with try and except

def divide_numbers():
    try:
        num1 = int(input("Enter first number: "))
        num2 = int(input("Enter second number: "))

        result = num1 / num2
        print(f"Result = {result}")

    except ZeroDivisionError:
        print("❌ You cannot divide by zero!")

    except ValueError:
        print("❌ Please enter valid numbers only!")

    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")

    else:
        print("✅ Division successful, no errors.")

    finally:
        print("🔔 Program finished (finally block always runs).")


# Run the function
divide_numbers()
