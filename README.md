# Garden Guardian - Data Engineering for Smart Agriculture

Complete solutions for all exercises in the Garden Guardian module focusing on Python exception handling for agricultural systems.

## Project Structure

```
├── ex0/ft_first_exception.py      - Basic temperature validation with error handling
├── ex1/ft_different_errors.py     - Different exception types demonstration
├── ex2/ft_custom_errors.py        - Custom exception hierarchy
├── ex3/ft_finally_block.py        - Resource cleanup with finally blocks
├── ex4/ft_raise_errors.py         - Raising custom errors with validation
└── ex5/ft_garden_management.py    - Comprehensive garden management system
```

## Solutions Overview

### Exercise 0: Agricultural Data Validation Pipeline
✅ Validates temperature sensor readings
✅ Handles ValueError for invalid inputs
✅ Range checking (0-40°C for plant safety)
✅ Demonstrates program resilience after errors

### Exercise 1: Different Types of Problems
✅ ValueError - invalid data conversions
✅ ZeroDivisionError - division operations
✅ FileNotFoundError - missing files
✅ KeyError - dictionary access
✅ Multiple exception handling in single block

### Exercise 2: Making Your Own Error Types
✅ GardenError base class
✅ PlantError for plant-specific issues
✅ WaterError for watering problems
✅ Exception inheritance hierarchy
✅ Catching by base class

### Exercise 3: Finally Block - Always Clean Up
✅ Watering system resource management
✅ Guaranteed cleanup with finally
✅ Error handling with proper resource closure
✅ try/except/finally structure

### Exercise 4: Raising Your Own Errors
✅ Plant health parameter validation
✅ Raising ValueError with descriptive messages
✅ Input validation patterns
✅ Helpful error messages

### Exercise 5: Garden Management System
✅ Comprehensive GardenManager class
✅ Integration of all error handling techniques
✅ Custom exceptions from Exercise 2
✅ Finally blocks for resource management
✅ Error raising for validation
✅ System resilience and error recovery

## Testing

Run each exercise individually:

```bash
# Exercise 0
python3 ex0/ft_first_exception.py

# Exercise 1
python3 ex1/ft_different_errors.py

# Exercise 2
python3 ex2/ft_custom_errors.py

# Exercise 3
python3 ex3/ft_finally_block.py

# Exercise 4
python3 ex4/ft_raise_errors.py

# Exercise 5
python3 ex5/ft_garden_management.py
```

## Key Features

### Code Quality
- ✅ Python 3.10+ compatible
- ✅ Type hints on all functions
- ✅ Comprehensive docstrings
- ✅ PEP 8 style compliant
- ✅ Clear variable names
- ✅ Educational comments

### Error Handling Concepts
- ✅ try/except blocks
- ✅ Multiple exception types
- ✅ Custom exception classes
- ✅ Exception inheritance
- ✅ finally blocks for cleanup
- ✅ Raising custom errors
- ✅ Error recovery patterns

### Agricultural Context
- ✅ Temperature sensor validation
- ✅ Plant health monitoring
- ✅ Water system management
- ✅ Resource cleanup
- ✅ Data integrity checks

## Sample Output

### Exercise 0: Temperature Validation
```
=== Garden Temperature Checker ===

Testing temperature: 25
Temperature 25.0°C is perfect for plants!

Testing temperature: abc
Error: 'abc' is not a valid number

Testing temperature: 100
Error: 100.0°C is too hot for plants (max 40°C)

Testing temperature: -50
Error: -50.0°C is too cold for plants (min 0°C)

All tests completed - program didn't crash!
```

### Exercise 5: Garden Management System
```
=== Garden Management System ===

Adding plants to garden...
Added tomato successfully
Added lettuce successfully
Error adding plant: Plant name cannot be empty!

Watering plants...
Opening watering system
Watering tomato - success
Watering lettuce - success
Closing watering system (cleanup)

Checking plant health...
tomato: healthy (water: 5, sun: 8)
Error checking lettuce: Water level 15 is too high (max 10)

Testing error recovery...
Caught GardenError: Not enough water in tank
System recovered and continuing...

Garden management system test complete!
```

## Learning Objectives Achieved

1. **Basic Exception Handling**: Understanding try/except blocks
2. **Exception Types**: Working with different built-in exceptions
3. **Custom Exceptions**: Creating domain-specific error types
4. **Resource Management**: Using finally for guaranteed cleanup
5. **Error Raising**: Validating input and raising appropriate errors
6. **Integration**: Combining all techniques in a real system
7. **Resilience**: Building systems that continue despite errors

## Submission

Each exercise is in its own directory (ex0/ through ex5/) with the required filename as specified in the project document. All files are ready for Git submission.

## Notes

- All code follows the project specifications exactly
- Type hints are included on all functions
- Docstrings explain purpose, parameters, returns, and exceptions
- Test functions demonstrate both success and error scenarios
- Code is educational and clearly demonstrates concepts
- Programs continue running after errors (resilience)

---

**Association 42 - Garden Guardian Project**
*Building resilient data pipelines for smart agriculture*
