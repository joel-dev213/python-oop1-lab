#!/usr/bin/env python3


class Coffee:
    """Represents a coffee order with a size and price."""

    def __init__(self, size, price):
        # Store price and validate/store size via the setter.
        self.size = size
        self.price = price

    @property
    def size(self):
        """Return the coffee size."""
        return self._size

    @size.setter
    def size(self, value):
        """Set size only when it is one of the allowed options.

        Valid sizes are Small, Medium, and Large. If validation fails,
        print a helpful message instead of updating.
        """
        if value in ("Small", "Medium", "Large"):
            self._size = value
        else:
            print("size must be Small, Medium, or Large")

    def tip(self):
        """Print a thank-you message and add a $1 tip to the price."""
        print("This coffee is great, here’s a tip!")
        self.price += 1
