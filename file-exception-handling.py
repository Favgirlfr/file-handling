def file_read_write():
    # Ask the user for the input filename
    filename = input("Enter the filename to read: ")

    try:
        # Open and read the file
        with open(filename, "r") as infile:
            content = infile.read()

        # Modify the content (example: convert to uppercase)
        modified_content = content.upper()

        # Write modified content to a new file
        new_filename = "modified_" + filename
        with open(new_filename, "w") as outfile:
            outfile.write(modified_content)

        print(f"✅ Modified content written to '{new_filename}'")

    except FileNotFoundError:
        print("❌ Error: File not found. Please check the filename and try again.")
    except PermissionError:
        print("❌ Error: Permission denied. Cannot read this file.")
    except Exception as e:
        print(f"❌ An unexpected error occurred: {e}")


# Run the program
file_read_write()
