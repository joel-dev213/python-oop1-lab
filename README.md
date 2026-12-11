# Bookstore OOP Lab

A small Python project that models bookstore items using object-oriented programming. It includes two classes:

- `Book`: represents a book with a title and a validated page count.
- `Coffee`: represents a coffee order with a validated size and a price that can be tipped.

## Description

This project demonstrates core Python OOP concepts:

- Defining classes with `__init__`
- Using properties (`@property` and setters) for validation
- Encapsulating behavior with instance methods

### Features

**Book (`lib/book.py`)**
- Stores a `title` and `page_count`.
- Validates `page_count`: only integer values are accepted.
- Prints `page_count must be an integer` when an invalid page count is assigned.
- `turn_page()` prints `Flipping the page...wow, you read fast!`.

**Coffee (`lib/coffee.py`)**
- Stores a `size` and `price`.
- Validates `size`: accepted values are `Small`, `Medium`, or `Large`.
- Prints `size must be Small, Medium, or Large` when an invalid size is assigned.
- `tip()` prints `This coffee is great, here’s a tip!` and increases the price by 1.

## Visuals

Passing test run:

![Pytest results showing all tests passing](images/tests-passing.png)

## Installation

1. Clone the repository:

   ```bash
   git clone git@github.com:joel-dev213/python-oop1-lab.git
   cd python-oop1-lab
   ```

2. Install dependencies with Pipenv:

   ```bash
   pipenv install
   pipenv shell
   ```

> This project was developed with the dependencies listed in `Pipfile` (including `pytest`).

## Usage

### Book

```python
from lib.book import Book

book = Book("And Then There Were None", 272)
print(book.title)       # And Then There Were None
print(book.page_count)  # 272

book.turn_page()        # Flipping the page...wow, you read fast!

book.page_count = "not an integer"
# prints: page_count must be an integer
```

### Coffee

```python
from lib.coffee import Coffee

coffee = Coffee(size="Large", price=3.50)
print(coffee.size)   # Large
print(coffee.price)  # 3.5

coffee.tip()
# prints: This coffee is great, here’s a tip!
print(coffee.price)  # 4.5

coffee.size = "Venti"
# prints: size must be Small, Medium, or Large
```

## Running Tests

Run the full test suite:

```bash
pytest -v
```

Or run each class's tests separately:

```bash
pytest -x testing/book_test.py
pytest -x testing/coffee_test.py
```

## Support

If you run into issues, open an issue in this repository with details about the problem and how to reproduce it.

## Contributing

Contributions are welcome for learning and improvement purposes.

1. Create a feature branch.
2. Make your changes and add/update tests as needed.
3. Ensure all tests pass.
4. Open a pull request with a clear description of the change.

See [CONTRIBUTING.md](CONTRIBUTING.md) for additional guidelines.

## License

This project is available under the terms in [LICENSE.md](LICENSE.md).

## Project Status

Completed lab: `Book` and `Coffee` classes are implemented, validated, and passing the provided test suite.
