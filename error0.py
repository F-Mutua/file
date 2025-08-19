# Error Handling Lab
def error_handling_lab():
    filename = input("Enter the filename to open: ")

    try:
        with open(filename, "r") as f:
            content = f.read()
        print("✅ File read successfully!")
        print("Here’s the content:\n")
        print(content)

    except FileNotFoundError:
        print("Error: The file does not exist. Please check the name.")
    except PermissionError:
        print("Error: You don’t have permission to open this file.")
    except Exception as e:
        print(f"Unexpected error: {e}")


error_handling_lab()
