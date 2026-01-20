# Main Module - Document Creator System
# This is the entry point for the application.
# Provides a CLI menu for creating documents and viewing statistics.

from factory import DocumentFactory
from counter import DocumentCounter


def display_menu():
    """Displays the main menu options to the user."""
    print("\n" + "=" * 40)
    print("     DOCUMENT CREATOR SYSTEM")
    print("=" * 40)
    print("1. Create a new document")
    print("2. View document count")
    print("3. Exit")
    print("-" * 40)


def display_document_types():
    """Shows available document types for creation."""
    types = DocumentFactory.get_available_types()
    print("\nAvailable document types:")
    for i, doc_type in enumerate(types, start=1):
        print(f"  {i}. {doc_type.upper()}")
    print()


def get_menu_choice():
    """
    Gets and validates the user's menu selection.
    Returns the choice as a string.
    """
    return input("Select an option (1-3): ").strip()


def create_document_flow():
    """
    Handles the document creation process.
    Shows available types, gets user selection, creates the document.
    """
    display_document_types()

    doc_type = input("Enter document type (pdf/word/text): ").strip()

    try:
        # Use the factory to create the document
        document = DocumentFactory.create_document(doc_type)

        # Display the result of reading the document
        print("\nDocument created successfully!")
        print(document.read())

    except ValueError as e:
        print(f"\nError: {e}")


def show_document_count():
    """Displays the total number of documents created in this session."""
    counter = DocumentCounter()
    count = counter.get_count()

    print(f"\nTotal documents created: {count}")

    if count == 0:
        print("No documents have been created yet.")
    elif count == 1:
        print("You have created 1 document so far.")
    else:
        print(f"You have created {count} documents so far.")


def main():
    """
    Main function that runs the document creator application.
    Implements the main loop for the CLI menu.
    """
    print("\nWelcome to the Document Creator System!")
    print("This system demonstrates Factory and Singleton design patterns.")

    while True:
        display_menu()
        choice = get_menu_choice()

        if choice == '1':
            # Create a new document
            create_document_flow()

        elif choice == '2':
            # Show document count
            show_document_count()

        elif choice == '3':
            # Exit the program
            counter = DocumentCounter()
            final_count = counter.get_count()
            print(f"\nSession summary: {final_count} document(s) created.")
            print("Thank you for using Document Creator. Goodbye!")
            break

        else:
            print("\nInvalid option. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()
