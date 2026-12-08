"""Convert a Celsius temperature to Fahrenheit and kelvin."""

import argparse
import math


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("celsius", type=float, help="temperature in degrees Celsius")
    celsius = parser.parse_args().celsius

    if not math.isfinite(celsius) or celsius < -273.15:
        parser.error("enter a finite temperature at or above absolute zero")

    fahrenheit = celsius * 1.8 + 32
    kelvin = celsius + 273.15
    if not math.isfinite(fahrenheit):
        parser.error("the converted value is too large to represent")

    print(f"Celsius:    {celsius:.2f} °C")
    print(f"Fahrenheit: {fahrenheit:.2f} °F")
    print(f"Kelvin:     {kelvin:.2f} K")


if __name__ == "__main__":
    main()
