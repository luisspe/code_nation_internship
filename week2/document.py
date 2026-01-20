# Document Module
# This module contains the base Document class and its subclasses.
# Implements the product hierarchy for the Factory Method pattern.

from abc import ABC, abstractmethod


class Document(ABC):
    """
    Abstract base class for all document types.
    Defines the interface that all concrete documents must implement.
    """

    @abstractmethod
    def read(self):
        """
        Returns a string describing the document type.
        Each subclass must provide its own implementation.
        """
        pass


class PDFDocument(Document):
    """
    Concrete implementation for PDF documents.
    Represents a portable document format file.
    """

    def read(self):
        """Returns information about the PDF document."""
        return "Reading a PDF document... [.pdf format]"


class WordDocument(Document):
    """
    Concrete implementation for Word documents.
    Represents a Microsoft Word document file.
    """

    def read(self):
        """Returns information about the Word document."""
        return "Reading a Word document... [.docx format]"


class TextDocument(Document):
    """
    Concrete implementation for plain text documents.
    Represents a simple text file.
    """

    def read(self):
        """Returns information about the text document."""
        return "Reading a Text document... [.txt format]"
