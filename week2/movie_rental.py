# Movie Rental Late Fee Calculator
# This program calculates the total amount to pay for movie rentals
# based on the movie category and the number of days the return is late.


# Movie categories with their rental price and late fee per day
# Format: code -> (category name, rental price, late fee per day)
MOVIE_CATEGORIES = {
    1: {"name": "FAVORITOS", "price": 2.50, "late_fee": 0.50},
    2: {"name": "NUEVOS", "price": 3.00, "late_fee": 0.75},
    3: {"name": "ESTRENOS", "price": 3.50, "late_fee": 1.00},
    4: {"name": "SUPER ESTRENOS", "price": 4.00, "late_fee": 1.50}
}


def display_categories():
    """Displays the movie category table with prices and late fees."""
    print("\n" + "=" * 65)
    print("                    MOVIE RENTAL CATEGORIES")
    print("=" * 65)
    print(f"{'CATEGORY':<20} {'PRICE':>10} {'CODE':>8} {'LATE FEE/DAY':>15}")
    print("-" * 65)

    for code, category in MOVIE_CATEGORIES.items():
        print(f"{category['name']:<20} ${category['price']:>8.2f} {code:>8} "
              f"${category['late_fee']:>13.2f}")

    print("=" * 65 + "\n")


def get_category_code():
    """
    Prompts the user to enter a movie category code.
    Validates that the code exists in the catalog.
    Returns the valid category code.
    """
    while True:
        try:
            code = int(input("Enter the movie category code: "))
            if code in MOVIE_CATEGORIES:
                return code
            else:
                print(f"Invalid code. Please enter a number between 1 and {len(MOVIE_CATEGORIES)}.")
        except ValueError:
            print("Invalid input. Please enter a number.")


def get_days_late():
    """
    Prompts the user to enter the number of days the movie return is late.
    Returns a non-negative integer.
    """
    while True:
        try:
            days = int(input("Enter the number of days late: "))
            if days < 0:
                print("Days cannot be negative. Please try again.")
                continue
            return days
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def calculate_total(category_code, days_late):
    """
    Calculates the total amount to pay based on the category and late days.
    Returns a tuple with (rental price, late fee amount, total).
    """
    category = MOVIE_CATEGORIES[category_code]
    rental_price = category['price']
    late_fee_total = days_late * category['late_fee']
    total = rental_price + late_fee_total

    return rental_price, late_fee_total, total


def display_receipt(category_code, days_late, rental_price, late_fee, total):
    """Displays a receipt with the breakdown of charges."""
    category = MOVIE_CATEGORIES[category_code]

    print("\n" + "-" * 40)
    print("           RENTAL RECEIPT")
    print("-" * 40)
    print(f"Category: {category['name']}")
    print(f"Rental Price: ${rental_price:.2f}")

    if days_late > 0:
        print(f"Days Late: {days_late}")
        print(f"Late Fee (${category['late_fee']:.2f} x {days_late}): ${late_fee:.2f}")

    print("-" * 40)
    print(f"TOTAL TO PAY: ${total:.2f} dollars")
    print("-" * 40)


def main():
    """Main function that runs the movie rental calculator."""
    print("=" * 45)
    print("     MOVIE RENTAL LATE FEE CALCULATOR")
    print("=" * 45)

    while True:
        # Display the category table
        display_categories()

        # Get category code from user
        category_code = get_category_code()

        # Get number of days late
        days_late = get_days_late()

        # Calculate the total
        rental_price, late_fee, total = calculate_total(category_code, days_late)

        # Display the receipt
        display_receipt(category_code, days_late, rental_price, late_fee, total)

        # Ask if user wants to process another rental
        print("\nDo you want to exit? Press 1 for YES, or any other number to continue: ", end="")
        try:
            choice = int(input())
            if choice == 1:
                print("\nThank you for using the Movie Rental System. Goodbye!")
                break
        except ValueError:
            # If invalid input, continue by default
            pass

        print()


if __name__ == "__main__":
    main()
