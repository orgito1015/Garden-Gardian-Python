#!/usr/bin/env python3
"""
Exercise 1: Different Types of Problems
Demonstrates handling various Python exception types
"""


def demonstrate_value_error() -> None:
    """Demonstrates ValueError when converting invalid data."""
    print("Testing ValueError...")
    try:
        # Try to convert text to integer
        value = int("abc")
        print(f"Converted value: {value}")
    except ValueError as e:
        print(f"Caught ValueError: {e}")


def demonstrate_zero_division_error() -> None:
    """Demonstrates ZeroDivisionError."""
    print("Testing ZeroDivisionError...")
    try:
        result = 10 / 0
        print(f"Result: {result}")
    except ZeroDivisionError as e:
        print(f"Caught ZeroDivisionError: {e}")


def demonstrate_file_not_found_error() -> None:
    """Demonstrates FileNotFoundError."""
    print("Testing FileNotFoundError...")
    try:
        with open("missing.txt", "r") as f:
            content = f.read()
    except FileNotFoundError as e:
        print(f"Caught FileNotFoundError: No such file 'missing.txt'")


def demonstrate_key_error() -> None:
    """Demonstrates KeyError when accessing missing dictionary key."""
    print("Testing KeyError...")
    try:
        garden_data = {"tomato": 5, "lettuce": 3}
        plant_count = garden_data["missing_plant"]
    except KeyError as e:
        print(f"Caught KeyError: {e}")


def demonstrate_multiple_errors() -> None:
    """Demonstrates catching multiple error types together."""
    print("Testing multiple errors together...")
    
    test_operations = [
        lambda: int("invalid"),
        lambda: 10 / 0,
        lambda: {"key": "value"}["missing"],
    ]
    
    for operation in test_operations:
        try:
            operation()
        except (ValueError, ZeroDivisionError, KeyError):
            print("Caught an error, but program continues!")


def garden_operations() -> None:
    """
    Main function demonstrating all error types in garden context.
    """
    pass  # Implementation contained in individual demonstration functions


def test_error_types() -> None:
    """
    Tests all different error types and shows program resilience.
    """
    print("=== Garden Error Types Demo ===\n")
    
    demonstrate_value_error()
    print()
    
    demonstrate_zero_division_error()
    print()
    
    demonstrate_file_not_found_error()
    print()
    
    demonstrate_key_error()
    print()
    
    demonstrate_multiple_errors()
    print()
    
    print("All error types tested successfully!")


if __name__ == "__main__":
    test_error_types()
