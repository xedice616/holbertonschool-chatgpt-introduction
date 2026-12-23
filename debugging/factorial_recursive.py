#!/usr/bin/python3
import sys

def factorial(n):
    """
    Function description:
        Calculate the factorial of a non-negative integer using recursion.
        The factorial of n is the product of all integers from 1 to n,
        and the factorial of 0 is 1.

    Parameters:
        n (int): The non-negative integer whose factorial is calculated.

    Returns:
        int: The factorial of n.
    """
    if n == 0:
        return 1
    else:
        return n * factorial(n-1)

f = factorial(int(sys.argv[1]))
print(f)
