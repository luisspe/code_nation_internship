# Counter Module
# This module implements the Singleton pattern for tracking document creation.
# Only one instance of DocumentCounter can exist in the system.


class DocumentCounter:
    """
    Singleton class that keeps track of how many documents have been created.

    The Singleton pattern ensures that only one instance of this class exists
    throughout the application lifetime. This is useful for maintaining a
    global count that all parts of the program can access and modify.
    """

    # Class-level variable to hold the single instance
    _instance = None

    def __new__(cls):
        """
        Override the __new__ method to control instance creation.
        If an instance already exists, return it instead of creating a new one.
        """
        if cls._instance is None:
            # No instance exists yet, create one
            cls._instance = super().__new__(cls)
            # Initialize the counter to zero
            cls._instance.count = 0
        return cls._instance

    def increment(self):
        """
        Increases the document count by one.
        Called whenever a new document is created.
        """
        self.count += 1

    def get_count(self):
        """
        Returns the current number of documents created.
        """
        return self.count

    def reset(self):
        """
        Resets the counter back to zero.
        Useful for testing or starting a new session.
        """
        self.count = 0
