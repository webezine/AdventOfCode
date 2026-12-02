# template.py
"""
Advent of Code - Day 03
Challenge: https://adventofcode.com/2025/day/3

--- Day 3: Lobby ---
You descend a short staircase, enter the surprisingly vast lobby, and are quickly cleared by the security checkpoint. When you get to the main elevators, however, you discover that each one has a red light above it: they're all offline.

"Sorry about that," an Elf apologizes as she tinkers with a nearby control panel. "Some kind of electrical surge seems to have fried them. I'll try to get them online soon."

You explain your need to get further underground. "Well, you could at least take the escalator down to the printing department, not that you'd get much further than that without the elevators working. That is, you could if the escalator weren't also offline."

"But, don't worry! It's not fried; it just needs power. Maybe you can get it running while I keep working on the elevators."

There are batteries nearby that can supply emergency power to the escalator for just such an occasion. The batteries are each labeled with their joltage rating, a value from 1 to 9. You make a note of their joltage ratings (your puzzle input). For example:

987654321111111
811111111111119
234234234234278
818181911112111
The batteries are arranged into banks; each line of digits in your input corresponds to a single bank of batteries. Within each bank, you need to turn on exactly two batteries; the joltage that the bank produces is equal to the number formed by the digits on the batteries you've turned on. For example, if you have a bank like 12345 and you turn on batteries 2 and 4, the bank would produce 24 jolts. (You cannot rearrange batteries.)

You'll need to find the largest possible joltage each bank can produce. In the above example:

In 987654321111111, you can make the largest joltage possible, 98, by turning on the first two batteries.
In 811111111111119, you can make the largest joltage possible by turning on the batteries labeled 8 and 9, producing 89 jolts.
In 234234234234278, you can make 78 by turning on the last two batteries (marked 7 and 8).
In 818181911112111, the largest joltage you can produce is 92.
The total output joltage is the sum of the maximum joltage from each bank, so in this example, the total output joltage is 98 + 89 + 78 + 92 = 357.

There are many batteries in front of you. Find the maximum joltage possible from each bank; what is the total output joltage?
"""

import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parent.parent))
from utils import load_lines


def part1(data: list[str]) -> int:
    total = 0
    for line in data:
        total += find_max_joltage(line)

    return total

def find_max_joltage(bank: str,  n: int = 2) -> int:
    """
    Choose the lexicographically maximum subsequence of length n from the digits in `bank`,
    preserving order. Returns the resulting number as int.
    """
    digits = [int(ch) for ch in bank.strip()]
    L = len(digits)
    if n <= 0 or L == 0:
        return 0
    if n >= L:
        return int(s)  # if n >= length, the whole number is the best subsequence

    result = []
    start = 0
    for k in range(n):
        # Last index we can start from so that we still have enough digits to fill remaining spots
        end = L - (n - k)
        # Find the maximum digit in the window [start, end] and its first occurrence
        max_digit = -1
        max_pos = start
        for i in range(start, end + 1):
            if digits[i] > max_digit:
                max_digit = digits[i]
                max_pos = i
                if max_digit == 9:  # early exit: can't beat 9
                    break
        result.append(max_digit)
        start = max_pos + 1  # next pick must come after this position

    return int("".join(map(str, result)))



def part2(data: str) -> int | str:
    total = 0
    for line in data:
        total += find_max_joltage(line, 12)

    return total

if __name__ == "__main__":
    day = int(Path(__file__).stem.replace("day", ""))
    data = load_lines(day)
    print(f"Day {day} - Advent of Code")
    print("Part 1:", part1(data)) #17445
    print("Part 2:", part2(data))