#!/usr/bin/python3
"""Prime number game"""


def isWinner(x, nums):
    """Returns the name of the player who won the most rounds, or None."""
    if x < 1 or not nums:
        return None

    max_n = max(nums)

    # Sieve of Eratosthenes
    sieve = [True] * (max_n + 1)
    sieve[0] = False
    if max_n >= 1:
        sieve[1] = False
    for i in range(2, int(max_n ** 0.5) + 1):
        if sieve[i]:
            for j in range(i * i, max_n + 1, i):
                sieve[j] = False

    # prime_count[n] is the number of primes from 1 to n
    prime_count = [0] * (max_n + 1)
    for i in range(1, max_n + 1):
        prime_count[i] = prime_count[i - 1] + (1 if sieve[i] else 0)

    maria = 0
    ben = 0
    for n in nums[:x]:
        if prime_count[n] % 2 == 1:
            maria += 1
        else:
            ben += 1

    if maria > ben:
        return "Maria"
    if ben > maria:
        return "Ben"
    return None
