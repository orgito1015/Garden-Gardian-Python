#!/usr/bin/env python3
"""
Exercise 2: Making Your Own Error Types
Creates custom exception hierarchy for garden-specific errors
"""


class GardenError(Exception):
    """Base exception for all garden-related errors."""
    pass


class PlantError(GardenError):
    """Exception for plant-related problems."""
    pass


class WaterError(GardenError):
    """Exception for watering-related problems."""
    pass


def check_plant_status(plant_name: str, is_healthy: bool) -> None:
    """
    Checks plant status and raises PlantError if unhealthy.
    
    Args:
        plant_name: Name of the plant
        is_healthy: Whether the plant is healthy
        
    Raises:
        PlantError: If plant is not healthy
    """
    if not is_healthy:
        raise PlantError(f"The {plant_name} plant is wilting!")


def check_water_level(water_amount: int) -> None:
    """
    Checks water tank level and raises WaterError if insufficient.
    
    Args:
        water_amount: Amount of water in tank
        
    Raises:
        WaterError: If water level is too low
    """
    if water_amount < 10:
        raise WaterError("Not enough water in the tank!")


def test_plant_error() -> None:
    """Demonstrates PlantError handling."""
    print("Testing PlantError...")
    try:
        check_plant_status("tomato", False)
    except PlantError as e:
        print(f"Caught PlantError: {e}")


def test_water_error() -> None:
    """Demonstrates WaterError handling."""
    print("Testing WaterError...")
    try:
        check_water_level(5)
    except WaterError as e:
        print(f"Caught WaterError: {e}")


def test_catching_all_garden_errors() -> None:
    """Demonstrates catching all garden errors with base class."""
    print("Testing catching all garden errors...")
    
    error_scenarios = [
        lambda: check_plant_status("tomato", False),
        lambda: check_water_level(5),
    ]
    
    for scenario in error_scenarios:
        try:
            scenario()
        except GardenError as e:
            print(f"Caught a garden error: {e}")


def test_custom_errors() -> None:
    """
    Main test function demonstrating custom error types.
    """
    print("=== Custom Garden Errors Demo ===\n")
    
    test_plant_error()
    print()
    
    test_water_error()
    print()
    
    test_catching_all_garden_errors()
    print()
    
    print("All custom error types work correctly!")


if __name__ == "__main__":
    test_custom_errors()
