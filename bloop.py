"""
Chapter XIII: Bloop and Floop and Gloop
Explorations and exercises related to the concepts of recursive functions,
self-reference, and strange loops as presented in this chapter of
Gödel, Escher, Bach by Douglas Hofstadter.

Bloop steps must rely on the following 'primordial steps' (PS)x
- PS I: adding any two natural numbers
- PS II: multiplying any two natural numbers
- PS III: determining if any two natural numbers are equal
- PS IV: determining the larger smaller of any two natural numbers

"""


def two_to_the_three_to_the(n):
    """
    Computes 2 raised to the power of (3 raised to the power of n).

    Args:
        n (int): The exponent for 3.

    Returns:
        int: The result of 2^(3^n).
    """

    CELL_ZERO = 1
    for i in range(n):  # bounded loop
        CELL_ZERO = 3 * CELL_ZERO  # PS II: multiplication
    CELL_ONE = 1
    for j in range(CELL_ZERO):  # bounded loop
        CELL_ONE = 2 * CELL_ONE  # PS II: multiplication
    return CELL_ONE


def minus(M, N):
    """
    Subtracts n from m using only addition and zero.
    If n > m, returns 0.

    Args:
        m (int): The minuend.
        n (int): The subtrahend.

    Returns:
        int: The result of m - n.
    """
    OUTPUT = 0

    if M < N:  # PS IV: determining larger/smaller
        return OUTPUT

    for i in range(M + 1):  # bounded loop; at most M+1 iterations
        if OUTPUT + N == M:  # PS I: addition
            return OUTPUT
        OUTPUT = OUTPUT + 1  # PS I: addition
