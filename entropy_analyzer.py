
"""Password entropy estimation module."""

import math
import string


def calculate_pool_size(pw):
    pool_size = 0

    if any(c in string.ascii_lowercase for c in pw):
        pool_size += 26

    if any(c in string.ascii_uppercase for c in pw):
        pool_size += 26

    if any(c in string.digits for c in pw):
        pool_size += 10

    if any(c in string.punctuation for c in pw):
        pool_size += 32

    return pool_size


def calculate_entropy(pw):
    pool_size = calculate_pool_size(pw)

    if not pw or pool_size == 0:
        return 0.0

    entropy = len(pw) * math.log2(pool_size)

    return round(entropy, 2)

