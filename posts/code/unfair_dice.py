"""Weekly dice that look fair but aren't. Run: python3 unfair_dice.py

The "dice" are a hash: a recipe that turns text into a number.
- plain_hash is FNV-1a. Labels that differ only at the end give similar numbers.
- mixed_hash adds the last scrambling step from another hash, MurmurHash3.
"""

PEOPLE = 20_000
WEEKS = 52
YEARLY_CHANCE = 0.29
WEEKLY_CHANCE = 1 - (1 - YEARLY_CHANCE) ** (1 / WEEKS)


def plain_hash(text):
    """FNV-1a, 32-bit: small, fast and very common."""
    h = 0x811C9DC5
    for byte in text.encode():
        h = ((h ^ byte) * 0x01000193) & 0xFFFFFFFF
    return h


def mixed_hash(text):
    """The same hash, plus the final mixing step from MurmurHash3."""
    h = plain_hash(text)
    h ^= h >> 16
    h = (h * 0x85EBCA6B) & 0xFFFFFFFF
    h ^= h >> 13
    h = (h * 0xC2B2AE35) & 0xFFFFFFFF
    h ^= h >> 16
    return h


def measure(hash_function):
    hits = 0
    people_hit = 0
    hit_three_times = 0
    for person in range(PEOPLE):
        year = [hash_function(f"person-{person}::{week}") / 2**32 < WEEKLY_CHANCE
                for week in range(WEEKS)]
        hits += sum(year)
        people_hit += any(year)
        hit_three_times += sum(year) >= 3
    return hits / (PEOPLE * WEEKS), people_hit / PEOPLE, hit_three_times


print("Weeks 20 to 29, person 42")
for name, function in (("plain hash", plain_hash), ("mixed hash", mixed_hash)):
    print(f"{name:12}", *(f"{function(f'person-42::{week}') / 2**32:.2f}" for week in range(20, 30)))

print(f"\n{'':12}{'weekly rate':>13}{'yearly rate':>13}{'hit 3+ times':>14}")
print(f"{'should be':12}{WEEKLY_CHANCE:>13.2%}{YEARLY_CHANCE:>13.1%}")
for name, function in (("plain hash", plain_hash), ("mixed hash", mixed_hash)):
    weekly, yearly, three = measure(function)
    print(f"{name:12}{weekly:>13.2%}{yearly:>13.1%}{three:>14}")
