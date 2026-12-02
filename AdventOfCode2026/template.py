# template.py
"""
Advent of Code - Day XX
Challenge: [Paste challenge description or link here]
"""

import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parent.parent))
from utils import load_lines

def part1(data: str) -> int | str:
    # TODO: implement solution
    return None

def part2(data: str) -> int | str:
    # TODO: implement solution
    return None

if __name__ == "__main__":
    day = int(Path(__file__).stem.replace("day", ""))
    data = load_lines(day)
    print(f"Day {day} - Advent of Code")
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))