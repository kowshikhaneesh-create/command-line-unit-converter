"""
Command-Line Unit Converter
Converts length, weight, and temperature.
"""

def km_to_miles(km):
    return km * 0.621371

def miles_to_km(miles):
    return miles / 0.621371

def kg_to_pounds(kg):
    return kg * 2.20462

def pounds_to_kg(pounds):
    return pounds / 2.20462

def celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32

def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5 / 9


def get_number(prompt):
    """Read a number and reject empty or non-numeric input."""
    while True:
        value = input(prompt).strip()
        if not value:
            print("Input cannot be empty. Please try again.")
            continue
        try:
            return float(value)
        except ValueError:
            print("Invalid input. Please enter a number.")


def main():
    while True:
        print("\n===== UNIT CONVERTER =====")
        print("1. Length (Kilometres and Miles)")
        print("2. Weight (Kilograms and Pounds)")
        print("3. Temperature (Celsius and Fahrenheit)")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            print("\n1. Kilometres to Miles")
            print("2. Miles to Kilometres")
            direction = input("Choose conversion (1-2): ").strip()
            if direction == "1":
                value = get_number("Enter kilometres: ")
                result = km_to_miles(value)
                print(f"{value:.2f} km = {result:.2f} miles")
            elif direction == "2":
                value = get_number("Enter miles: ")
                result = miles_to_km(value)
                print(f"{value:.2f} miles = {result:.2f} km")
            else:
                print("Unknown conversion option.")

        elif choice == "2":
            print("\n1. Kilograms to Pounds")
            print("2. Pounds to Kilograms")
            direction = input("Choose conversion (1-2): ").strip()
            if direction == "1":
                value = get_number("Enter kilograms: ")
                result = kg_to_pounds(value)
                print(f"{value:.2f} kg = {result:.2f} pounds")
            elif direction == "2":
                value = get_number("Enter pounds: ")
                result = pounds_to_kg(value)
                print(f"{value:.2f} pounds = {result:.2f} kg")
            else:
                print("Unknown conversion option.")

        elif choice == "3":
            print("\n1. Celsius to Fahrenheit")
            print("2. Fahrenheit to Celsius")
            direction = input("Choose conversion (1-2): ").strip()
            if direction == "1":
                value = get_number("Enter temperature in Celsius: ")
                result = celsius_to_fahrenheit(value)
                print(f"{value:.2f} °C = {result:.2f} °F")
            elif direction == "2":
                value = get_number("Enter temperature in Fahrenheit: ")
                result = fahrenheit_to_celsius(value)
                print(f"{value:.2f} °F = {result:.2f} °C")
            else:
                print("Unknown conversion option.")

        elif choice == "4":
            print("Thank you for using the Unit Converter!")
            break

        else:
            print("Invalid menu choice. Please select 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
