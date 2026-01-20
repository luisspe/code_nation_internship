# Discount Promotion Program
# This program simulates a store promotion where customers who spend $100 or more
# get to pick a random colored ball that determines their discount.

import random


# Define the ball colors and their corresponding discounts
# Each ball number (0-5) maps to a color and discount percentage
BALL_PROMOTIONS = {
    0: {"color": "White", "discount": 0},
    1: {"color": "Red", "discount": 5},
    2: {"color": "Blue", "discount": 10},
    3: {"color": "Green", "discount": 15},
    4: {"color": "Yellow", "discount": 20},
    5: {"color": "Black", "discount": 25}
}

# Minimum purchase amount required to participate in the promotion
MINIMUM_PURCHASE = 100.00


def display_promotion_table():
    """Shows the discount table with all ball colors and their discounts."""
    print("\n========= PROMOTION TABLE =========")
    print("Ball Color      Discount")
    print("----------------------------")
    for ball_num, info in BALL_PROMOTIONS.items():
        discount_str = f"{info['discount']}%" if info['discount'] > 0 else "No discount"
        print(f"{info['color']:<15} {discount_str}")
    print("===================================\n")


def get_purchase_amount():
    """
    Prompts the user to enter their total purchase amount.
    Validates that the input is a positive number.
    Returns the purchase amount as a float.
    """
    while True:
        try:
            amount = float(input("Enter your total purchase amount: $"))
            if amount < 0:
                print("Amount cannot be negative. Please try again.")
                continue
            return amount
        except ValueError:
            print("Invalid input. Please enter a valid number.")


def pick_random_ball():
    """
    Generates a random number between 0 and 5 to simulate
    picking a ball from the promotion container.
    Returns the ball number.
    """
    return random.randint(0, 5)


def calculate_discounted_total(original_amount, discount_percentage):
    """
    Calculates the final amount after applying the discount.
    Returns the discounted total.
    """
    discount_amount = original_amount * (discount_percentage / 100)
    return original_amount - discount_amount


def run_promotion(purchase_amount):
    """
    Runs the ball lottery promotion for eligible customers.
    Displays the result and calculates the final amount to pay.
    """
    print("\nCongratulations! You qualify for our promotion!")
    print("You get to pick a random ball to determine your discount!")

    input("Press Enter to pick your ball...")

    # Pick a random ball
    ball_number = pick_random_ball()
    ball_info = BALL_PROMOTIONS[ball_number]

    print(f"\nYou picked the {ball_info['color']} ball!")

    if ball_info['discount'] == 0:
        print("Unfortunately, the white ball means no discount this time.")
        print(f"Your total remains: ${purchase_amount:.2f}")
    else:
        discount = ball_info['discount']
        final_amount = calculate_discounted_total(purchase_amount, discount)
        savings = purchase_amount - final_amount

        print(f"You got a {discount}% discount!")
        print(f"\nOriginal total: ${purchase_amount:.2f}")
        print(f"Discount ({discount}%): -${savings:.2f}")
        print(f"New total to pay: ${final_amount:.2f}")


def main():
    """Main function that runs the discount promotion program."""
    print("=" * 45)
    print("   WELCOME TO THE STORE DISCOUNT PROMOTION")
    print("=" * 45)

    # Show the promotion table so customers know the possible discounts
    display_promotion_table()

    print(f"Spend ${MINIMUM_PURCHASE:.2f} or more to participate!\n")

    while True:
        # Get the customer's purchase amount
        purchase_amount = get_purchase_amount()

        # Check if the customer qualifies for the promotion
        if purchase_amount < MINIMUM_PURCHASE:
            print(f"\nSorry, your purchase of ${purchase_amount:.2f} does not qualify.")
            print(f"You need to spend at least ${MINIMUM_PURCHASE:.2f} for the promotion.")
            print(f"Total to pay: ${purchase_amount:.2f}")
        else:
            # Customer qualifies, run the promotion
            run_promotion(purchase_amount)

        # Ask if the user wants to continue
        print("\n" + "-" * 45)
        continue_choice = input("Process another customer? (y/n): ").strip().lower()
        if continue_choice != 'y':
            print("\nThank you for using the promotion system. Goodbye!")
            break
        print()


if __name__ == "__main__":
    main()
