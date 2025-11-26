def check_pass_fail():
    """Asks for a user's marks (0-100) and prints if they passed or failed."""
    while True:
        try:
            marks_str = input("Enter your marks (0-100): ")
            marks = int(marks_str)

            if 0 <= marks <= 100:
                if marks >= 50:
                    print("Result: Pass")
                else:
                    print("Result: Fail")
                break  # Exit the loop after a successful check
            else:
                # This runs if the number is outside the 0-100 range
                print("Error: Marks must be between 0 and 100. Please try again.")

        except ValueError:
            # This runs if the user enters text that is not a number
            print("Invalid input. Please enter a number.")


if __name__ == "__main__":
    check_pass_fail()
