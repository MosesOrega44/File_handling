# read from input.txt and write modified content to output.txt

with open("input.txt", "r") as infile:
    content = infile.read()

# modify the content (for example, uppercase it)
modified_content = content.upper()

with open("output.txt", "w") as outfile:
    outfile.write(modified_content)

print("File has been read, modified, and written successfully!")




filename = input("Enter the filename to read: ")

try:
    with open(filename, "r") as f:
        data = f.read()
    print("\nFile contents:\n")
    print(data)

except FileNotFoundError:
    print("Error: The file does not exist.")
except PermissionError:
    print("Error: You don’t have permission to read this file.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")
