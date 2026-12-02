#!/usr/bin/env python3
"""temperature_converter.py - converts between Celsius and Fahrenheit.

Usage:
    python3 temperature_converter.py 100 C
    python3 temperature_converter.py 212 F
"""

import argparse
import sys


def celsius_to_fahrenheit(celsius):
    """Convert a temperature from Celsius to Fahrenheit."""
    return celsius * 9 / 5 + 32


def fahrenheit_to_celsius(fahrenheit):
    """Convert a temperature from Fahrenheit to Celsius."""
    return (fahrenheit - 32) * 5 / 9


def main():
    parser = argparse.ArgumentParser(description="Convert between Celsius and Fahrenheit.")
    parser.add_argument("value", type=float, help="the temperature to convert")
    parser.add_argument("unit", choices=["C", "F"], type=str.upper,
                        help="the unit of the given temperature (C or F)")
    args = parser.parse_args()

    if args.unit == "C":
        result = celsius_to_fahrenheit(args.value)
        print(f"{args.value:.2f} C = {result:.2f} F")
    else:
        result = fahrenheit_to_celsius(args.value)
        print(f"{args.value:.2f} F = {result:.2f} C")
    return 0


if __name__ == "__main__":
    sys.exit(main())
