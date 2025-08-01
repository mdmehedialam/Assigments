"""
24-Hour Clock Alarm Calculator
Author: Md Mehedi Alam
Date: 01Aug2025
Class: CS500_01
Description: This program calculates what time an alarm will go off on a 24-hour clock.
It asks the user for the current time and hours to wait, then outputs the alarm time.
"""

def calculate_alarm_time():
    """
    Calculate what time the alarm will go off on a 24-hour clock.
    """
    print("=" * 50)
    print("24-HOUR CLOCK ALARM CALCULATOR")
    print("=" * 50)
    
    try:
        # Get current time from user
        current_time = int(input("Enter the current time (0-23 hours): "))
        
        # Validate current time input
        if current_time < 0 or current_time > 23:
            print("Error: Current time must be between 0 and 23!")
            return
        
        # Get hours to wait for alarm
        hours_to_wait = int(input("Enter the number of hours to wait for the alarm: "))
        
        # Validate hours to wait input
        if hours_to_wait < 0:
            print("Error: Hours to wait cannot be negative!")
            return
        
        # Calculate alarm time using modulo 24
        alarm_time = (current_time + hours_to_wait) % 24
        
        # Display results
        print("\n" + "-" * 40)
        print("ALARM CALCULATION:")
        print("-" * 40)
        print(f"Current time:    {current_time:>2} hours")
        print(f"Hours to wait:   {hours_to_wait:>2} hours")
        print("-" * 40)
        print(f"Alarm will go off at: {alarm_time:>2} hours")
        
        # Convert to 12-hour format for better understanding
        if alarm_time == 0:
            time_12hr = "12:00 AM (midnight)"
        elif alarm_time < 12:
            time_12hr = f"{alarm_time}:00 AM"
        elif alarm_time == 12:
            time_12hr = "12:00 PM (noon)"
        else:
            time_12hr = f"{alarm_time - 12}:00 PM"
        
        print(f"                ({time_12hr})")
        print("-" * 40)
        
    except ValueError:
        print("Error: Please enter valid integers for time values!")
    except Exception as e:
        print(f"An error occurred: {e}")

def main():
    """
    Main function that runs the clock alarm calculator.
    """
    print("WELCOME TO THE 24-HOUR CLOCK ALARM CALCULATOR")
    print("This program calculates what time your alarm will go off.")
    print("Example: If it's currently 13 (1 PM) and you wait 50 hours,")
    print("         the alarm will go off at 15 (3 PM).")
    
    while True:
        calculate_alarm_time()
        
        # Ask if user wants to calculate another alarm
        try:
            another = input("\nCalculate another alarm? (y/n): ").lower().strip()
            if another != 'y':
                print("\nThank you for using the Clock Alarm Calculator!")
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
    PSEUDOCODE FOR 24-HOUR CLOCK ALARM CALCULATOR
==============================================

START
    DISPLAY "WELCOME TO THE 24-HOUR CLOCK ALARM CALCULATOR"
    DISPLAY "This program calculates what time your alarm will go off."
    DISPLAY "Example: If it's currently 13 (1 PM) and you wait 50 hours,"
    DISPLAY "         the alarm will go off at 15 (3 PM)."
   
    WHILE True DO
        CALL calculate_alarm_time()
       
        PROMPT user to "Calculate another alarm? (y/n): "
        READ another_alarm
       
        IF another_alarm != 'y' THEN
            DISPLAY "Thank you for using the Clock Alarm Calculator!"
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

FUNCTION calculate_alarm_time()
    DISPLAY "=================================================="
    DISPLAY "24-HOUR CLOCK ALARM CALCULATOR"
    DISPLAY "=================================================="
   
    PROMPT user to "Enter the current time (0-23 hours): "
    READ current_time
   
    IF current_time < 0 OR current_time > 23 THEN
        DISPLAY "Error: Current time must be between 0 and 23!"
        RETURN
    END IF
   
    PROMPT user to "Enter the number of hours to wait for the alarm: "
    READ hours_to_wait
   
    IF hours_to_wait < 0 THEN
        DISPLAY "Error: Hours to wait cannot be negative!"
        RETURN
    END IF
   
    CALCULATE alarm_time = (current_time + hours_to_wait) MOD 24
   
    DISPLAY empty line
    DISPLAY "----------------------------------------"
    DISPLAY "ALARM CALCULATION:"
    DISPLAY "----------------------------------------"
    DISPLAY "Current time:    ", current_time, " hours"
    DISPLAY "Hours to wait:   ", hours_to_wait, " hours"
    DISPLAY "----------------------------------------"
    DISPLAY "Alarm will go off at: ", alarm_time, " hours"
   
    // Convert to 12-hour format for display
    IF alarm_time = 0 THEN
        time_12hr = "12:00 AM (midnight)"
    ELSE IF alarm_time < 12 THEN
        time_12hr = alarm_time + ":00 AM"
    ELSE IF alarm_time = 12 THEN
        time_12hr = "12:00 PM (noon)"
    ELSE
        time_12hr = (alarm_time - 12) + ":00 PM"
    END IF
   
    DISPLAY "                (", time_12hr, ")"
    DISPLAY "----------------------------------------"
   
    IF input is not a valid integer THEN
        DISPLAY "Error: Please enter valid integers for time values!"
    END IF
   
END FUNCTION

KEY ALGORITHMS USED:
===================

1. MODULO OPERATION (24-hour clock):
   - Formula: alarm_time = (current_time + hours_to_wait) % 24
   - This ensures the result stays within 0-23 range
   - Example: (13 + 50) % 24 = 63 % 24 = 15

2. INPUT VALIDATION:
   - Check for negative values
   - Check for valid integer input using try-catch
   - Check for time range (0-23)

3. 12-HOUR TIME CONVERSION:
   - 0 → 12:00 AM (midnight)
   - 1-11 → 1:00 AM to 11:00 AM
   - 12 → 12:00 PM (noon)
   - 13-23 → 1:00 PM to 11:00 PM

4. LOOP CONTROL:
   - While loop for multiple calculations
   - User-controlled exit condition
   - Graceful handling of program interruption

EXAMPLE CALCULATIONS:
====================

Example 1 (from assignment):
- Current time: 13 hours
- Hours to wait: 50 hours
- Calculation: (13 + 50) % 24 = 63 % 24 = 15
- Result: 15 hours (3:00 PM)

    """