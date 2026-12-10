


def create_file():
    with open("student.txt", "w") as file:
        file.write("Welcome to Python File Handling!\n")
    print("File created successfully!")


def write_file():
    data = input("Enter text to write: ")

    with open("student.txt", "w") as file:
        file.write(data + "\n")

    print("Data written successfully!")


def read_file():
    try:
        with open("student.txt", "r") as file:
            content = file.read()

        print("\nFile Content:")
        print(content)

    except FileNotFoundError:
        print("File does not exist. Create it first.")


def append_file():
    data = input("Enter additional text: ")

    try:
        with open("student.txt", "a") as file:
            file.write(data + "\n")

        print("Data added successfully!")

    except OSError:
        print("Unable to write to the file.")


def search_file():
    word = input("Enter word to search: ")

    try:
        with open("student.txt", "r") as file:
            content = file.read()

        if word.lower() in content.lower():
            print("Word found in the file!")
        else:
            print("Word not found.")

    except FileNotFoundError:
        print("File does not exist.")


def main():
    while True:
        print("\n===== FILE MANAGEMENT SYSTEM =====")
        print("1. Create File")
        print("2. Write to File")
        print("3. Read File")
        print("4. Append Data")
        print("5. Search Word")
        print("6. Exit")

        try:
            choice = int(input("Enter your choice: "))

            if choice == 1:
                create_file()

            elif choice == 2:
                write_file()

            elif choice == 3:
                read_file()

            elif choice == 4:
                append_file()

            elif choice == 5:
                search_file()

            elif choice == 6:
                print("Thank you!")
                break

            else:
                print("Invalid choice. Select 1 to 6.")

        except ValueError:
            print("Please enter a valid number.")


if __name__ == "__main__":
    main()
