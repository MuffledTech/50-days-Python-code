# Example: Handling file errors with try and except

def read_file():
    try:
        filename = input("Enter the file name: ")
        with open(filename, "r") as f:
            data = f.read()
            print("\n✅ File content:")
            print(data)

    except FileNotFoundError:
        print("❌ File not found! Please check the name and try again.")

    except PermissionError:
        print("❌ You don’t have permission to open this file.")

    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")

    else:
        print("\n✅ File read successfully without errors.")

    finally:
        print("🔔 Program finished (finally always runs).")


# Run the program
read_file()
