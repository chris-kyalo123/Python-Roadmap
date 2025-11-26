def largest_number():
    """Asks for two numbers and determines which is larger."""
    while True:
        try:
            num1 = int(input("Enter the 1st number: "))
            num2 = int(input("Enter the 2nd number: "))

            if num1 > num2:
                print(f"{num1} is greater than {num2}.")
            elif num2 > num1:
                print(f"{num2} is greater than {num1}.")
            else:
                print("Both numbers are equal.")

            break  # Exit the loop after a successful comparison

        except ValueError:
            print("Invalid input. Please enter valid whole numbers.")


if __name__ == "__main__":
    largest_number()
