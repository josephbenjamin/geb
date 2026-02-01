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

# Within bloop, functions that are defined in terms of the primordial steps can be called within
# other functions, as it is considered as simple as a primordial step itself. This is a crucial
# aspect of bloop.

def remainder(M, N):
    """
    Computes the remainder of M divided by N using addition, multiplication,
    equality, and comparison, as well as the previously defined minus() function.

    Args:
        M (int): The dividend.
        N (int): The divisor.
    """
    OUTPUT = 0
    if M == 0:  # PS III: equality
        return OUTPUT

    for i in range(M):  # bounded loop; at most M iterations
        CELL_ZERO = i * N # PS II: multiplication
        OUTPUT = minus(M, CELL_ZERO) # use previously defined minus() function
        if OUTPUT < N:  # PS IV: comparison
            return OUTPUT


# Within Bloop, procedures that return Yes/No answers are called 'tests' rather than 'functions'.
# Given python limitations we will implement tests as functions that return True/False and denote
# with _Q suffix.

def prime_Q(N):
    """
    Tests if a number N is prime using only addition, multiplication, equality, and comparison.

    Args:
        N (int): The number to test for primality.
    """
    OUTPUT = False
    if N <= 1: # PS IV: comparison
        return OUTPUT
    
    CELL_ZERO = 2
    for i in range(minus(N, 2)): # bounded loop; using previously defined minus() function
        if remainder(N, CELL_ZERO) == 0:  # use previously defined remainder() function
            return OUTPUT
        CELL_ZERO = CELL_ZERO + 1  # PS I: increment to check next divisor
    
    OUTPUT = True # crucial this is outside the loop
    return OUTPUT

def goldbach_Q(N):
    """
    Tests if a number N is a Goldbach number (can be expressed as the sum of two primes)
    using only addition, multiplication, equality, comparison, and previously defined functions.

    Args:
        N (int): The number to test for being a Goldbach number.
    """
    OUTPUT = False
    CELL_ZERO = 2
    for i in range(N):
        if prime_Q(CELL_ZERO) and prime_Q(minus(N, CELL_ZERO)):  # use previously defined prime_Q() and minus() functions
            OUTPUT = True
            return OUTPUT
        CELL_ZERO = CELL_ZERO + 1  # PS I: addition

    return OUTPUT

def odd_prime_Q(N):
    """
    Tests if a number N is an odd prime using only addition, multiplication,
    equality, comparison, and previously defined functions.

    Args:
        N (int): The number to test for being an odd prime.
    """
    OUTPUT = False
    if N == 2:
        return OUTPUT
    OUTPUT = prime_Q(N)  # use previously defined prime_Q() function
    return OUTPUT

def goldbach_Q(N):
    """
    Tests if a number N is a Goldbach number (can be expressed as the sum of two primes)
    using only addition, multiplication, equality, comparison, and previously defined functions.

    Args:
        N (int): The number to test for being a Goldbach number.
    """
    OUTPUT = False
    CELL_ZERO = 2
    for i in range(N):
        if odd_prime_Q(CELL_ZERO) and odd_prime_Q(minus(N, CELL_ZERO)):  # use previously defined prime_Q() and minus() functions
            print(f"Goldbach pair found: {CELL_ZERO} + {minus(N, CELL_ZERO)} = {N}")
            OUTPUT = True
            return OUTPUT
        CELL_ZERO = CELL_ZERO + 1  # PS I: addition

    return OUTPUT

def factorial(N):
    """
    Computes the factorial of N using only addition, multiplication,
    equality, comparison, and previously defined functions.

    Args:
        N (int): The number to compute the factorial of.
    """
    OUTPUT = 1
    if N == 0:  # PS III: equality
        return OUTPUT

    CELL_ZERO = 1
    for i in range(minus(N, 1)):  # bounded loop; at most N iterations
        CELL_ZERO = CELL_ZERO + 1  # PS I: addition
        OUTPUT = OUTPUT * (CELL_ZERO)
    
    return OUTPUT

def pi_digit(N):
    """
    Computes the N-th digit of pi using only addition, multiplication,
    equality, comparison, and previously defined functions.

    Args:
        N (int): The position of the digit of pi to compute.
    """
    # THIS IS HARD
    pass