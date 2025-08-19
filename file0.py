# File Read & Write Challenge
def file_read_write():
    
    with open("input.txt", "r") as f:
        lines = f.readlines()

    
    modified_lines = []
    for i, line in enumerate(lines, start=1):
        modified_lines.append(f"{i}: {line}")

    
    with open("output.txt", "w") as f:
        f.writelines(modified_lines)

    print("✅ File modified and saved as 'output.txt'.")

file_read_write()
