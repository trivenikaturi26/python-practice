
def calculate_average():
    try:
        name = input("Enter student name: ")

        mark1 = float(input("Enter mark 1: "))
        mark2 = float(input("Enter mark 2: "))
        mark3 = float(input("Enter mark 3: "))
        if not all(0 <= mark <= 100 for mark in [mark1, mark2, mark3]):
            raise ValueError("Marks must be between 0 and 100.")

        total = mark1 + mark2 + mark3
        average = total / 3

    except ValueError as error:
        print("Input Error:", error)

    except ZeroDivisionError:
        print("Error: Cannot divide by zero.")

    else:
        print("\n----- STUDENT RESULT -----")
        print("Student Name:", name)
        print("Total Marks:", total)
        print("Average Marks:", round(average, 2))

        if average >= 90:
            print("Grade: A")
        elif average >= 75:
            print("Grade: B")
        elif average >= 50:
            print("Grade: C")
        else:
            print("Grade: Fail")

    finally:
        print("\nProgram execution completed.")



calculate_average()
