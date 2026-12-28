##temperature unit converter

temperature = float(input("Enter the temperature: "))
unit = input("Is the temperature in Celsius or Fahrenheit? (C/F/K): ")

if unit == "C":
    temperature_in_fahrenheit = (temperature * 9/5) + 32
    temperature_in_kelvin = temperature + 273.15
    print(f"The temperature in Fahrenheit is: {temperature_in_fahrenheit:.2f} °F")
    print(f"The temperature in Kelvin is: {temperature_in_kelvin:.2f} K")
elif unit == "F":
    temperature_in_celsius = (temperature - 32) * 5/9
    temperature_in_kelvin = (temperature - 32) * 5/9 + 273.15
    print(f"The temperature in Celsius is: {temperature_in_celsius:.2f} °C")
    print(f"The temperature in Kelvin is: {temperature_in_kelvin:.2f} K")
elif unit == "K":
    temperature_in_celsius = temperature - 273.15
    temperature_in_fahrenheit = (temperature_in_celsius * 9/5) + 32
    print(f"The temperature in Celsius is: {temperature_in_celsius:.2f} °C")
    print(f"The temperature in Fahrenheit is: {temperature_in_fahrenheit:.2f} °F")
else:
    print("Error: Invalid input. Please enter 'C' for Celsius, 'F' for Fahrenheit, or 'K' for Kelvin.")
    