#!/usr/bin/env python3
# Created by : Adrian student
# Date : 03th DEC 2026
# This program asks the user for the length and width
# of a triangle , calculates its area and then displays
# the result to the user.


def calc_area(base, height):
    # calculate the area of the triangle
    area = (base * height) / 2

    # Display the area of the triangle to user
    print(f"The area of this triangle is : {area}m²")


def main():
    # Get the base of the triangle from user
    base_from_user = float(input("Enter the base of the triangle(m) : "))

    # Get the height of the triangle from user
    height_from_user = float(input("Enter the height of the triangle(m) : "))

    # Set a condition if user enter a negative height value
    if height_from_user > 0:

        # Set a condition if user enter a negative base value
        if base_from_user > 0:

            # call function Calc_area ()
            calc_area(base_from_user, height_from_user)

        else:
            print(" The base of the triangle has to be greater than 0")

    else:
        print(" The height of the triangle has to be greater than 0")


if __name__ == "__main__":
    main()
