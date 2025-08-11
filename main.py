#!/usr/bin/env python3
"""
Math Operations Calculator
A simple CLI application for basic mathematical operations.
"""

def add(a, b):
    """Add two numbers"""
    return a + b

def subtract(a, b):
    """Subtract two numbers"""
    return a - b

def get_number(prompt):
    """Get a valid number from user input"""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid number.")

def main():
    """Main application loop"""
    print("Welcome to Math Operations Calculator!")
    print("=" * 40)
    
    while True:
        try:
            # Get user input
            num1 = get_number("Enter the first number: ")
            num2 = get_number("Enter the second number: ")
            
            # Get operation choice
            print("\nSelect operation:")
            print("1. Addition")
            print("2. Subtraction")
            
            choice = input("Enter your choice (1 or 2): ").strip()
            
            # Perform calculation
            if choice == "1":
                result = add(num1, num2)
                print(f"\nResult: {num1} + {num2} = {result}")
            elif choice == "2":
                result = subtract(num1, num2)
                print(f"\nResult: {num1} - {num2} = {result}")
            else:
                print("Invalid choice! Please select 1 or 2.")
                continue
            
            # Ask if user wants to continue
            again = input("\nDo you want to perform another calculation? (y/n): ").strip().lower()
            if again not in ['y', 'yes']:
                print("Thank you for using Math Calculator!")
                break
                
        except KeyboardInterrupt:
            print("\nThank you for using Math Calculator!")
            break

if __name__ == "__main__":
    main()
