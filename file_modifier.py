def main():
    # Ask user for the input file
    filename = input("Enter the filename to read: ").strip()

    # Try to read the file
    try:
        with open(filename, "r", encoding="utf-8") as infile:
            content = infile.read()
    except Exception as e:
        print(f"Error reading file: {e}")
        return

    # Modify content (convert to uppercase)
    modified_content = content.upper()

    # Write modified content to new file
    output_file = "output.txt"
    try:
        with open(output_file, "w", encoding="utf-8") as outfile:
            outfile.write(modified_content)
        print(f"Success: Modified content written to '{output_file}'.")
    except Exception as e:
        print(f"Error writing file: {e}")


if __name__ == "__main__":
    main()
