#!/usr/bin/env python3


class Book:
    """Represents a book in the bookstore with a title and page count."""

    def __init__(self, title, page_count):
        # Store the book title and validate/store page_count via the setter.
        self.title = title
        self.page_count = page_count

    @property
    def page_count(self):
        """Return the current page count."""
        return self._page_count

    @page_count.setter
    def page_count(self, value):
        """Set page_count only when the value is an integer.

        If validation fails, print a helpful message instead of updating.
        """
        if isinstance(value, int):
            self._page_count = value
        else:
            print("page_count must be an integer")

    def turn_page(self):
        """Simulate turning a page in the book."""
        print("Flipping the page...wow, you read fast!")
