#!/usr/bin/env python3
"""
Exercise 0: Agricultural Data Validation Pipeline
Handles temperature sensor data validation with error handling
"""


def check_temperature(temp_str: str) -> float:
    """
    Validates and returns temperature reading from sensor.
    
    Args:
        temp_str: String input from sensor/user
        
    Returns:
        Valid temperature value
        
    Raises:
        ValueError: If input is not a number or out of range
    """
    try:
        # Try to convert string to number
        temperature = float(temp_str)
        
        # Check if temperature is in valid range for plants
        if temperature < 0:
            raise ValueError(
                f"{temperature}°C is too cold for plants (min 0°C)"
            )
        elif temperature > 40:
            raise ValueError(
                f"{temperature}°C is too hot for plants (max 40°C)"
            )
        
        return temperature
        
    except ValueError as e:
        # Check if it's our custom message or conversion error
        if "too cold" in str(e) or "too hot" in str(e):
            raise  # Re-raise our custom error
        else:
            # It's a conversion error
            raise ValueError(f"'{temp_str}' is not a valid number")


def test_temperature_input() -> None:
    """
    Demonstrates temperature validation with various inputs.
    """
    print("=== Garden Temperature Checker ===\n")
    
    # Test cases: (input, description)
    test_cases = [
        ("25", "good temperature"),
        ("abc", "invalid text"),
        ("100", "too hot"),
        ("-50", "too cold"),
    ]
    
    for temp_input, description in test_cases:
        print(f"Testing temperature: {temp_input}")
        try:
            temp = check_temperature(temp_input)
            print(f"Temperature {temp}°C is perfect for plants!\n")
        except ValueError as e:
            print(f"Error: {e}\n")
    
    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    test_temperature_input()
