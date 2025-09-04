"""
Module for basic calculator operations.

This module provides functions to perform addition, subtraction, multiplication,
and division on two numbers.

Functions
---------
add(a, b)
    Returns the sum of a and b.

subtract(a, b)
    Returns the difference between a and b.

multiply(a, b)
    Returns the product of a and b.

divide(a, b)
    Returns the quotient of a divided by b.
"""

def add(a, b):
    """
    Add two numbers.

    Parameters
    ----------
    a : float or int
        First number to add.
    b : float or int
        Second number to add.

    Returns
    -------
    float or int
        The sum of a and b.

    Notes
    -----
    This function simply returns the result of a + b.
    """
    return a + b

def subtract(a, b):
    """
    Subtract one number from another.

    Parameters
    ----------
    a : float or int
        Number from which to subtract.
    b : float or int
        Number to subtract.

    Returns
    -------
    float or int
        The result of a - b.

    Notes
    -----
    This function returns the difference between a and b.
    """
    return a - b

def multiply(a, b):
    """
    Multiply two numbers.

    Parameters
    ----------
    a : float or int
        First number to multiply.
    b : float or int
        Second number to multiply.

    Returns
    -------
    float or int
        The product of a and b.

    Notes
    -----
    This function returns the result of a * b.
    """
    return a * b

def divide(a, b):
    """
    Divide one number by another.

    Parameters
    ----------
    a : float or int
        Numerator.
    b : float or int
        Denominator.

    Returns
    -------
    float
        The result of a / b.

    Raises
    ------
    ZeroDivisionError
        If b is zero.

    Notes
    -----
    This function returns the result of a / b.
    """
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return a / b
#example usage
if __name__ == "__main__":
    num1 = 10
    num2 = 5

    print(f"Addition: {add(num1, num2)}")
    print(f"Subtraction: {subtract(num1, num2)}")
    print(f"Multiplication: {multiply(num1, num2)}")
    print(f"Division: {divide(num1, num2)}")