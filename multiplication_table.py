#!/usr/bin/env python3
# Created By: Maeva Tchuenga
# Date: 11, 02 2026
# Create a program that enters a multiplication table for elementary students from 0 to 9.
def main():
    # Display the multiplication table
    for counter1 in range(10):
        for counter2 in range(10):
            product = counter1 * counter2
            print(f"{counter1} x {counter2} = {product}")
        print()  # Print a new line after each row of the table


if __name__ == "__main__":
    main()