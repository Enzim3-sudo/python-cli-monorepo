"""
Main module with small utilities for testing.
"""


def greet(name: str) -> str:
    """Return a greeting for the given name.

    Strip whitespace and fallback to 'World' for empty names.
    """
    if name is None:
        raise TypeError("name must not be None")
    s = str(name).strip()
    return f"Hello, {s or 'World'}"


def add_numbers(a, b):
    """Return the sum of two numbers (supports int/float)."""
    try:
        return a + b
    except TypeError:
        raise


def main():
    """Simple CLI entrypoint for manual testing."""
    msg = greet("project placeholder")
    print(msg)


if __name__ == "__main__":
    main()
