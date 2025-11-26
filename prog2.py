import datetime


def calculate_age():
    """Asks for the user's birth year and calculates their current age."""
    current_year = datetime.datetime.now().year

    while True:
        try:
            birth_year_str = input("Enter your year of birth: ")
            birth_year = int(birth_year_str)

            if birth_year > current_year:
                print("The year of birth cannot be in the future. Please try again.")
            elif birth_year < 1900:  # Assuming a reasonable lower limit
                print("That seems a bit old! Please enter a valid year (e.g., 1995).")
            else:
                age = current_year - birth_year
                is_adult = age >= 18

                print(f"You are approximately {age} years old.")
                print(f"Are you an adult? {is_adult}")
                break
        except ValueError:
            print(
                "Invalid input. Please enter a number for the year of birth (e.g., 1995)."
            )


if __name__ == "__main__":
    calculate_age()
