#TODO: define Global Constants


def main():
    temperature_type = get_temperature_type()
    temperature = get_temperature(temperature_type)
    display_conversion(temperature_type, temperature)

# TODO: complete this function which prompt user for the temperature type (C or F) until a valid input is received.
def get_temperature_type():
    temperature_type = input("Enter the unit of the temperature (C for Celsius, F for Fahrenheit): ")
    if temperature_type == "C" or temperature_type == "F":
        return temperature_type
    else:
        print("Invalid input. Please enter 'C' for Celsius or 'F' for Fahrenheit.")
        return get_temperature_type()

# TODO: complete this function which prompt user for the temperature until a valid value is received.
def get_temperature(temperature_type):
    temperature = float(input("Enter temperature you want to convert: "))
    if temperature_type == "C":
        if temperature < -273.15:
            print("Temperature cannot be below absolute zero (-273.15°C).")
            return get_temperature(temperature_type)
        else:
            return temperature
    elif temperature_type == "F":
        if temperature < -459.67:
            print("Temperature cannot be below absolute zero (-459.67°F).")
            return get_temperature(temperature_type)
        else:
            return temperature

# TODO: complete this function which perform conversion based on the type
def display_conversion(temperature_type, temperature):
    celsius = (temperature - 32) * 5/9
    fahrenheit = (temperature * 9/5) + 32

    if temperature_type == "C":
        print(f"{temperature} degrees Celsius is equal to {fahrenheit:.2f} degrees Fahrenheit.")
    elif temperature_type == "F":
        print(f"{temperature} degrees Fahrenheit is equal to {celsius:.2f} degrees Celsius.")

if __name__ == "__main__":
    main()