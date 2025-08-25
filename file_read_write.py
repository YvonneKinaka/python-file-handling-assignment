

# Open the input file in read mode
with open("input.txt", "r") as file:
    content = file.readlines()

# (uppercase + line numbers)
modified_content = []
for i, line in enumerate(content, start=1):
    modified_content.append(f"{i}: {line.strip().upper()}\n")

# Write new content to a new file
with open("output.txt", "w") as file:
    file.writelines(modified_content)

print(" File processed successfully! Modified content saved to 'output.txt'.")
