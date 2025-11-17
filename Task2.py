# Step 1: Taking user input and write
user_text = input("Enter data: ")

with open("output.txt", "w") as file:
    file.write(user_text + "\n")

print("Initial text written to output.txt.")

# Step 2: Appending additional data
other_text = input("Enter additional text to append: ")

with open("output.txt", "a") as file:
    file.write(other_text + "\n")

print("Additional text appended to output.txt.")

# Step 3: Read and display final content
print("\nFinal content of output.txt:")
with open("output.txt", "r") as file:
    for line in file:
        print(line.strip())
