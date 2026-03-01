#!/usr/bin/env python3
"""
Exercise 5: Garden Management System
Comprehensive system integrating all error handling concepts
"""

from typing import Dict, Optional


# Custom Exceptions (from Exercise 2)
class GardenError(Exception):
    """Base exception for all garden-related errors."""
    pass


class PlantError(GardenError):
    """Exception for plant-related problems."""
    pass


class WaterError(GardenError):
    """Exception for watering-related problems."""
    pass


class GardenManager:
    """Manages garden operations with comprehensive error handling."""
    
    def __init__(self) -> None:
        """Initialize garden manager with empty plant registry."""
        self.plants: Dict[str, Dict[str, int]] = {}
        self.water_tank_level: int = 100
    
    def add_plant(self, name: str, water_need: int = 5, sun_need: int = 8) -> None:
        """
        Adds a plant to the garden.
        
        Args:
            name: Plant name
            water_need: Water requirement (1-10)
            sun_need: Sunlight requirement (2-12)
            
        Raises:
            PlantError: If plant name is invalid
            ValueError: If parameters are out of range
        """
        # Validate plant name
        if not name or name.strip() == "":
            raise PlantError("Plant name cannot be empty!")
        
        # Validate water need
        if water_need < 1 or water_need > 10:
            raise ValueError(
                f"Water need must be between 1-10, got {water_need}"
            )
        
        # Validate sun need
        if sun_need < 2 or sun_need > 12:
            raise ValueError(
                f"Sun need must be between 2-12, got {sun_need}"
            )
        
        self.plants[name] = {"water": water_need, "sun": sun_need}
        print(f"Added {name} successfully")
    
    def water_plants(self) -> None:
        """
        Waters all plants in the garden with proper cleanup.
        
        Raises:
            WaterError: If water tank is empty
        """
        print("Opening watering system")
        
        try:
            if self.water_tank_level < 10:
                raise WaterError("Not enough water in tank")
            
            for plant_name in self.plants:
                print(f"Watering {plant_name} - success")
                self.water_tank_level -= 5
                
        finally:
            # Always close watering system
            print("Closing watering system (cleanup)")
    
    def check_plant_health(self, plant_name: str) -> str:
        """
        Checks health of a specific plant.
        
        Args:
            plant_name: Name of plant to check
            
        Returns:
            Health status message
            
        Raises:
            PlantError: If plant doesn't exist
            ValueError: If plant parameters are invalid
        """
        if plant_name not in self.plants:
            raise PlantError(f"Plant '{plant_name}' not found in garden")
        
        plant_data = self.plants[plant_name]
        water = plant_data["water"]
        sun = plant_data["sun"]
        
        # Validate stored data
        if water > 10:
            raise ValueError(f"Water level {water} is too high (max 10)")
        if sun > 12:
            raise ValueError(f"Sun hours {sun} is too high (max 12)")
        
        return f"{plant_name}: healthy (water: {water}, sun: {sun})"
    
    def set_water_level(self, level: int) -> None:
        """
        Sets water tank level (for testing).
        
        Args:
            level: New water level
        """
        self.water_tank_level = level


def test_adding_plants() -> None:
    """Tests adding plants with valid and invalid inputs."""
    print("Adding plants to garden...")
    manager = GardenManager()
    
    # Valid plants
    try:
        manager.add_plant("tomato", 5, 8)
    except (PlantError, ValueError) as e:
        print(f"Error adding plant: {e}")
    
    try:
        manager.add_plant("lettuce", 6, 7)
    except (PlantError, ValueError) as e:
        print(f"Error adding plant: {e}")
    
    # Invalid plant (empty name)
    try:
        manager.add_plant("", 5, 8)
    except (PlantError, ValueError) as e:
        print(f"Error adding plant: {e}")
    
    return manager


def test_watering(manager: GardenManager) -> None:
    """Tests watering with cleanup."""
    print("\nWatering plants...")
    try:
        manager.water_plants()
    except WaterError as e:
        print(f"Error: {e}")


def test_health_checks(manager: GardenManager) -> None:
    """Tests plant health checks."""
    print("\nChecking plant health...")
    
    # Check valid plant
    try:
        status = manager.check_plant_health("tomato")
        print(status)
    except (PlantError, ValueError) as e:
        print(f"Error checking tomato: {e}")
    
    # Manually set invalid data to test validation
    manager.plants["lettuce"]["water"] = 15
    
    try:
        status = manager.check_plant_health("lettuce")
        print(status)
    except (PlantError, ValueError) as e:
        print(f"Error checking lettuce: {e}")


def test_error_recovery(manager: GardenManager) -> None:
    """Tests that system continues after errors."""
    print("\nTesting error recovery...")
    
    # Set low water level to trigger error
    manager.set_water_level(5)
    
    try:
        manager.water_plants()
    except GardenError as e:
        print(f"Caught GardenError: {e}")
    
    print("System recovered and continuing...")


def test_garden_management() -> None:
    """
    Main test function integrating all error handling concepts.
    """
    print("=== Garden Management System ===\n")
    
    # Test adding plants
    manager = test_adding_plants()
    
    # Test watering
    test_watering(manager)
    
    # Test health checks
    test_health_checks(manager)
    
    # Test error recovery
    test_error_recovery(manager)
    
    print("\nGarden management system test complete!")


if __name__ == "__main__":
    test_garden_management()
