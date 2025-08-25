# Error Handling 

def read_and_write_file():
    try:
        # Ask the user for the filename
        input_file = input("Enter the name of the file to read: ")

        # Open the file safely
        with open(input_file, "r") as file:
            content = file.readlines()


        modified_content = []
        for i, line in enumerate(content, start=1):
            modified_content.append(f"{i}: {line.strip().upper()}\n")

        # Save into new file
        output_file = "output.txt"
        with open(output_file, "w") as file:
            file.writelines(modified_content)

        print(f" File processed successfully! Modified content saved to '{output_file}'.")

    except FileNotFoundError:
        print(" Error: The file was not found. Please check the filename and try again.")
    except PermissionError:
        print(" Error: You do not have permission to read this file.")
    except Exception as e:
        print(f" Unexpected error: {e}")


# Run the program
read_and_write_file()
