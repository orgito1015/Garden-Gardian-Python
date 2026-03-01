#!/usr/bin/env python3
"""
Exercise 4: Raising Your Own Errors
Demonstrates raising custom errors with validation
"""


def check_plant_health(
    plant_name: str,
    water_level: int,
    sunlight_hours: int
) -> str:
    """
    Validates plant health parameters.
    
    Args:
        plant_name: Name of the plant (must not be empty)
        water_level: Water level (1-10)
        sunlight_hours: Hours of sunlight (2-12)
        
    Returns:
        Success message if all parameters are valid
        
    Raises:
        ValueError: If any parameter is invalid
    """
    # Check plant name
    if not plant_name or plant_name.strip() == "":
        raise ValueError("Plant name cannot be empty!")
    
    # Check water level
    if water_level < 1:
        raise ValueError(
            f"Water level {water_level} is too low (min 1)"
        )
    elif water_level > 10:
        raise ValueError(
            f"Water level {water_level} is too high (max 10)"
        )
    
    # Check sunlight hours
    if sunlight_hours < 2:
        raise ValueError(
            f"Sunlight hours {sunlight_hours} is too low (min 2)"
        )
    elif sunlight_hours > 12:
        raise ValueError(
            f"Sunlight hours {sunlight_hours} is too high (max 12)"
        )
    
    return f"Plant '{plant_name}' is healthy!"


def test_good_values() -> None:
    """Tests with valid parameters."""
    print("Testing good values...")
    try:
        result = check_plant_health("tomato", 5, 8)
        print(result)
    except ValueError as e:
        print(f"Error: {e}")


def test_empty_plant_name() -> None:
    """Tests with empty plant name."""
    print("Testing empty plant name...")
    try:
        check_plant_health("", 5, 8)
    except ValueError as e:
        print(f"Error: {e}")


def test_bad_water_level() -> None:
    """Tests with invalid water level."""
    print("Testing bad water level...")
    try:
        check_plant_health("tomato", 15, 8)
    except ValueError as e:
        print(f"Error: {e}")


def test_bad_sunlight_hours() -> None:
    """Tests with invalid sunlight hours."""
    print("Testing bad sunlight hours...")
    try:
        check_plant_health("tomato", 5, 0)
    except ValueError as e:
        print(f"Error: {e}")


def test_plant_checks() -> None:
    """
    Main test function demonstrating error raising.
    """
    print("=== Garden Plant Health Checker ===\n")
    
    test_good_values()
    print()
    
    test_empty_plant_name()
    print()
    
    test_bad_water_level()
    print()
    
    test_bad_sunlight_hours()
    print()
    
    print("All error raising tests completed!")


if __name__ == "__main__":
    test_plant_checks()
