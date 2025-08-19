def file_read_write():
    
    filename = input("Enter the filename to read: ")

    try:
        
        with open(filename, "r") as f:
            lines = f.readlines() 

        
        modified_lines = []
        for i, line in enumerate(lines, start=1):
            modified_lines.append(f"{i}: {line}")

        
        with open("output.txt", "w") as f:
            f.writelines(modified_lines)

        
        print("Success! Modified file saved as 'output.txt' with line numbers.")

    
    except FileNotFoundError:
        print("Error: File not found. Please check the filename and try again.")
    except PermissionError:
        print("Error: Permission denied. You don’t have access to this file.")
    except Exception as e:
        print(f"Unexpected error: {e}")


# Run the program
file_read_write()
