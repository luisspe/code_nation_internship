# Factory Module
# This module implements the Factory Method pattern for creating documents.
# The factory decides which document type to instantiate based on user input.

from document import PDFDocument, WordDocument, TextDocument
from counter import DocumentCounter


class DocumentFactory:
    """
    Factory class that creates document instances based on the requested type.

    The Factory Method pattern provides a way to create objects without
    specifying the exact class to instantiate. The factory handles the
    creation logic and returns the appropriate document type.
    """

    # Map of document type strings to their corresponding classes
    _document_types = {
        'pdf': PDFDocument,
        'word': WordDocument,
        'text': TextDocument
    }

    @classmethod
    def create_document(cls, doc_type):
        """
        Creates and returns a document of the specified type.

        Args:
            doc_type: A string indicating the document type ('pdf', 'word', 'text')

        Returns:
            An instance of the requested document type.

        Raises:
            ValueError: If the document type is not recognized.
        """
        # Normalize the input to lowercase for case-insensitive matching
        doc_type = doc_type.lower().strip()

        if doc_type not in cls._document_types:
            valid_types = ', '.join(cls._document_types.keys())
            raise ValueError(f"Unknown document type: '{doc_type}'. "
                             f"Valid types are: {valid_types}")

        # Get the appropriate document class and create an instance
        document_class = cls._document_types[doc_type]
        document = document_class()

        # Increment the global document counter
        counter = DocumentCounter()
        counter.increment()

        return document

    @classmethod
    def get_available_types(cls):
        """
        Returns a list of all available document types.
        Useful for displaying options to the user.
        """
        return list(cls._document_types.keys())
