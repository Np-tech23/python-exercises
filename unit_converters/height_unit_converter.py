#Height unit converter

height = float(input("Enter the height: "))
response = input("Is the height in feet or meters? (ft/m): ")

if response == "m":
    height_in_feet = height * 3.28084
    print(f"The height in feet is: {height_in_feet:.2f} ft")
elif response == "ft":
    height_in_meters = height / 3.28084
    print(f"The height in meters is: {height_in_meters:.2f} m")
else:
    print("Error: Invalid input. Please enter 'ft' for feet or 'm' for meters.")