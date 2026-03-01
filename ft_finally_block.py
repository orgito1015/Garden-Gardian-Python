#!/usr/bin/env python3
"""
Exercise 3: Finally Block - Always Clean Up
Demonstrates resource cleanup with finally blocks
"""

from typing import List, Optional


def water_plants(plant_list: List[Optional[str]]) -> None:
    """
    Waters plants from the list with proper cleanup.
    
    Args:
        plant_list: List of plant names to water
        
    Raises:
        ValueError: If a plant name is invalid (None)
    """
    # Open watering system
    print("Opening watering system")
    
    try:
        # Water each plant
        for plant in plant_list:
            if plant is None:
                raise ValueError("Cannot water None - invalid plant!")
            print(f"Watering {plant}")
            
    except ValueError as e:
        print(f"Error: {e}")
        raise  # Re-raise to let caller know about the error
        
    finally:
        # Always close the watering system, even if error occurred
        print("Closing watering system (cleanup)")


def test_normal_watering() -> None:
    """Tests watering with valid plant list."""
    print("Testing normal watering...")
    try:
        water_plants(["tomato", "lettuce", "carrots"])
        print("Watering completed successfully!")
    except ValueError:
        pass  # Error already printed


def test_watering_with_error() -> None:
    """Tests watering with invalid plant list."""
    print("Testing with error...")
    try:
        water_plants(["tomato", None, "carrots"])
    except ValueError:
        pass  # Error already printed
    
    print("Cleanup always happens, even with errors!")


def test_watering_system() -> None:
    """
    Main test function demonstrating finally block behavior.
    """
    print("=== Garden Watering System ===\n")
    
    test_normal_watering()
    print()
    
    test_watering_with_error()


if __name__ == "__main__":
    test_watering_system()
