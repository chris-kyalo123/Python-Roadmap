def check_even_or_odd():
    """Asks a user for a number and checks if it is even or odd."""
    while True:
        try:
            num_str = input("Enter a whole number: ")
            number = int(num_str)

            if number % 2 == 0:
                print(f"The number {number} is Even.")
            else:
                print(f"The number {number} is Odd.")

            break  # Exit the loop after a successful check
        except ValueError:
            print("Invalid input. Please enter a valid whole number.")


if __name__ == "__main__":
    check_even_or_odd()
