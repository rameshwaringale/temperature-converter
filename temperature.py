def to_celsius(value, unit):
    converters = {
        "C": lambda x: x,
        "F": lambda x: (x - 32) * 5/9,
        "K": lambda x: x - 273.15
    }
    return converters[unit](value)


def from_celsius(value, unit):
    converters = {
        "C": lambda x: x,
        "F": lambda x: (x * 9/5) + 32,
        "K": lambda x: x + 273.15
    }
    return converters[unit](value)


print("TEMPERATURE CONVERTER")
print("Units: C (Celsius), F (Fahrenheit), K (Kelvin)")

from_unit = input("Convert FROM (C/F/K): ").upper()
to_unit = input("Convert TO (C/F/K): ").upper()

try:
    temperature = float(input("Enter temperature value: "))

    if from_unit not in ["C", "F", "K"] or to_unit not in ["C", "F", "K"]:
        print("Invalid unit selection.")
    else:
        base = to_celsius(temperature, from_unit)
        result = from_celsius(base, to_unit)
        print(f"Result: {round(result, 2)} {to_unit}")

except ValueError:
    print("Invalid input. Enter a number.")
