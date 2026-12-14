#!/usr/bin/env python3
# Created By: Maeva Tchuenga
# Date: 12, 14 2026
# Create a program that creates a multiplication table for elementary school from 0 to 9
def main():
    for counter1 in range(10):
        for counter2 in range(10):
            if counter1 <= 9 and counter2 <= 9:
                print(f"{counter1} x {counter2} = {counter1 * counter2}")
        print("\n")

    else:
        print("Finished creating multiplication table.")


if __name__ == "__main__":
    main()
