"""
Restaurant Meal Calculator
Author: Md Mehedi Alam
Date: 01Aug2025
Class: CS500_01
Description: This program calculates the total amount of a meal purchased at a restaurant,
including 18% tip and 7% sales tax.
"""

def calculate_meal_total():
    """
    Calculate the total amount of a meal including tip and tax.
    """
    print("=" * 50)
    print("RESTAURANT MEAL CALCULATOR")
    print("=" * 50)
    
    try:
        # Get the food charge from user
        food_charge = float(input("Enter the charge for the food: $"))
        
        # Validate input
        if food_charge < 0:
            print("Error: Food charge cannot be negative!")
            return
        
        # Calculate tip (18%)
        tip_amount = food_charge * 0.18
        
        # Calculate sales tax (7%)
        sales_tax = food_charge * 0.07
        
        # Calculate total price
        total_price = food_charge + tip_amount + sales_tax
        
        # Display results
        print("\n" + "-" * 40)
        print("MEAL BREAKDOWN:")
        print("-" * 40)
        print(f"Food Charge:     ${food_charge:>10.2f}")
        print(f"Tip (18%):       ${tip_amount:>10.2f}")
        print(f"Sales Tax (7%):  ${sales_tax:>10.2f}")
        print("-" * 40)
        print(f"TOTAL PRICE:     ${total_price:>10.2f}")
        print("-" * 40)
        
    except ValueError:
        print("Error: Please enter a valid number for the food charge!")
    except Exception as e:
        print(f"An error occurred: {e}")

def main():
    """
    Main function that runs the restaurant meal calculator.
    """
    print("WELCOME TO THE RESTAURANT MEAL CALCULATOR")
    print("This program calculates your meal total including tip and tax.")
    
    while True:
        calculate_meal_total()
        
        # Ask if user wants to calculate another meal
        try:
            another = input("\nCalculate another meal? (y/n): ").lower().strip()
            if another != 'y':
                print("\nThank you for using the Restaurant Meal Calculator!")
                print("Goodbye!")
                break
        except KeyboardInterrupt:
            print("\n\nProgram interrupted by user.")
            print("Goodbye!")
            break
        except Exception as e:
            print(f"An unexpected error occurred: {e}")
            break

if __name__ == "__main__":
    main()

"""
SEUDOCODE FOR RESTAURANT MEAL CALCULATOR
==========================================

START
    DISPLAY "WELCOME TO THE RESTAURANT MEAL CALCULATOR"
    DISPLAY "This program calculates your meal total including tip and tax."
   
    WHILE True DO
        CALL calculate_meal_total()
       
        PROMPT user to "Calculate another meal? (y/n): "
        READ another_meal
       
        IF another_meal != 'y' THEN
            DISPLAY "Thank you for using the Restaurant Meal Calculator!"
            DISPLAY "Goodbye!"
            BREAK
        END IF
       
        IF user interrupts program THEN
            DISPLAY "Program interrupted by user."
            DISPLAY "Goodbye!"
            BREAK
        END IF
       
    END WHILE
   
END

FUNCTION calculate_meal_total()
    DISPLAY "=================================================="
    DISPLAY "RESTAURANT MEAL CALCULATOR"
    DISPLAY "=================================================="
   
    PROMPT user to "Enter the charge for the food: $"
    READ food_charge
   
    IF food_charge < 0 THEN
        DISPLAY "Error: Food charge cannot be negative!"
        RETURN
    END IF
   
    CALCULATE tip_amount = food_charge * 0.18
    CALCULATE sales_tax = food_charge * 0.07
    CALCULATE total_price = food_charge + tip_amount + sales_tax
   
    DISPLAY empty line
    DISPLAY "----------------------------------------"
    DISPLAY "MEAL BREAKDOWN:"
    DISPLAY "----------------------------------------"
    DISPLAY "Food Charge:     $", food_charge formatted to 2 decimal places, right-aligned to 10 spaces
    DISPLAY "Tip (18%):       $", tip_amount formatted to 2 decimal places, right-aligned to 10 spaces
    DISPLAY "Sales Tax (7%):  $", sales_tax formatted to 2 decimal places, right-aligned to 10 spaces
    DISPLAY "----------------------------------------"
    DISPLAY "TOTAL PRICE:     $", total_price formatted to 2 decimal places, right-aligned to 10 spaces
    DISPLAY "----------------------------------------"
   
    IF input is not a valid number THEN
        DISPLAY "Error: Please enter a valid number for the food charge!"
    END IF
   
END FUNCTION

KEY ALGORITHMS USED:
===================

1. PERCENTAGE CALCULATIONS:
   - Tip: tip_amount = food_charge * 0.18
   - Tax: sales_tax = food_charge * 0.07
   - Total: total_price = food_charge + tip_amount + sales_tax

2. INPUT VALIDATION:
   - Check for negative values
   - Check for valid numeric input using try-catch

3. FORMATTING:
   - Right-align monetary values to 10 spaces
   - Format to 2 decimal places
   - Use consistent spacing and borders

4. LOOP CONTROL:
   - While loop for multiple calculations
   - User-controlled exit condition
   - Graceful handling of program interruption

EXAMPLE CALCULATION:
===================

Input: food_charge = $25.50

Calculations:
- tip_amount = $25.50 * 0.18 = $4.59
- sales_tax = $25.50 * 0.07 = $1.79
- total_price = $25.50 + $4.59 + $1.79 = $31.88

Output:

MEAL BREAKDOWN:

Food Charge:     $     25.50
Tip (18%):       $      4.59
Sales Tax (7%):  $      1.79

TOTAL PRICE:     $     31.88

"""