# Product Gallery Invoice Program
# This program displays a product catalog and allows users to create
# an invoice by selecting products and quantities.


# Product catalog: code -> (name, price)
PRODUCT_CATALOG = {
    1: {"name": "Laptop", "price": 899.99},
    2: {"name": "Wireless Mouse", "price": 29.99},
    3: {"name": "Keyboard", "price": 79.99},
    4: {"name": "Monitor 24 inch", "price": 249.99},
    5: {"name": "USB Hub", "price": 24.99},
    6: {"name": "Headphones", "price": 59.99},
    7: {"name": "Webcam HD", "price": 89.99},
    8: {"name": "External SSD 1TB", "price": 129.99},
    9: {"name": "Phone Charger", "price": 19.99},
    10: {"name": "Tablet Stand", "price": 34.99}
}


def display_catalog():
    """Displays the product catalog with codes, names, and prices."""
    print("\n" + "=" * 55)
    print("              PRODUCT CATALOG")
    print("=" * 55)
    print(f"{'CODE':<6} {'PRODUCT':<25} {'PRICE':>10}")
    print("-" * 55)

    for code, product in PRODUCT_CATALOG.items():
        print(f"{code:<6} {product['name']:<25} ${product['price']:>9.2f}")

    print("=" * 55 + "\n")


def get_product_code():
    """
    Asks the user to enter a product code.
    Returns the code if valid, or None if user wants to finish.
    """
    while True:
        user_input = input("Enter product code (or 0 to finish): ").strip()

        # Check if user wants to finish
        if user_input == '0':
            return None

        try:
            code = int(user_input)
            if code in PRODUCT_CATALOG:
                return code
            else:
                print(f"Product code {code} not found. Please try again.")
        except ValueError:
            print("Invalid input. Please enter a number.")


def get_quantity():
    """
    Asks the user to enter the quantity for a product.
    Returns a positive integer.
    """
    while True:
        try:
            quantity = int(input("Enter quantity: "))
            if quantity <= 0:
                print("Quantity must be greater than zero.")
                continue
            return quantity
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def print_invoice(cart):
    """
    Prints a formatted invoice with all purchased items.
    cart is a list of dictionaries containing product info and quantity.
    """
    if not cart:
        print("\nNo items purchased. Invoice not generated.")
        return

    print("\n")
    print("=" * 60)
    print("                      INVOICE")
    print("=" * 60)
    print(f"{'PRODUCT':<25} {'QTY':>6} {'PRICE':>10} {'SUBTOTAL':>12}")
    print("-" * 60)

    total = 0
    for item in cart:
        subtotal = item['price'] * item['quantity']
        total += subtotal
        print(f"{item['name']:<25} {item['quantity']:>6} ${item['price']:>9.2f} ${subtotal:>10.2f}")

    print("-" * 60)
    print(f"{'TOTAL TO PAY:':<44} ${total:>10.2f}")
    print("=" * 60)
    print("\nThank you for your purchase!")


def main():
    """Main function that runs the product invoice program."""
    print("=" * 45)
    print("    WELCOME TO THE PRODUCT STORE")
    print("=" * 45)

    # Shopping cart to store selected items
    cart = []

    # Main shopping loop
    while True:
        display_catalog()

        # Get product selection from user
        product_code = get_product_code()

        # Check if user wants to finish shopping
        if product_code is None:
            break

        # Get quantity for the selected product
        product = PRODUCT_CATALOG[product_code]
        print(f"Selected: {product['name']} - ${product['price']:.2f}")

        quantity = get_quantity()

        # Add item to cart
        cart_item = {
            "name": product['name'],
            "price": product['price'],
            "quantity": quantity
        }
        cart.append(cart_item)

        subtotal = product['price'] * quantity
        print(f"Added {quantity}x {product['name']} to cart. Subtotal: ${subtotal:.2f}")

        # Ask if user wants to continue shopping
        continue_shopping = input("\nAdd another product? (y/n): ").strip().lower()
        if continue_shopping != 'y':
            break

    # Generate and print the invoice
    print_invoice(cart)


if __name__ == "__main__":
    main()
